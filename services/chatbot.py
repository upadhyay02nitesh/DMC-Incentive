"""Site assistant: answers questions about The DMC Caribbean.

Two modes, chosen automatically:

* Claude mode (ANTHROPIC_API_KEY set) — Claude answers from a knowledge base
  built out of content/*.py at import time. Because the site is static that
  text never changes between requests, so it sits in a cached system prompt:
  after the first call it is billed at the cache-read rate. The site publishes
  no prices, so cost questions are routed to the team, never answered.

* Offline mode (no key, or the API is unreachable) — keyword answers built
  from the same content. The widget keeps working in a demo with no key.
"""

import logging
import os

from content import experiences as experiences_content
from content import islands as islands_content
from content import services as services_content
from content import site as site_content

logger = logging.getLogger(__name__)

MODEL = "claude-opus-5"
MAX_TURNS = 20            # messages of history accepted from the browser
MAX_CHARS = 1500          # per user message


# ---------------------------------------------------------------------------
# Knowledge base — rendered once from content/, identical on every request so
# the cached prefix stays byte-stable.
# ---------------------------------------------------------------------------
def _join(paragraphs):
    return " ".join(p.replace("**", "") for p in paragraphs)


def _knowledge():
    s, lines = site_content, []
    add = lines.append

    add(f"# {s.BRAND} — {s.DESCRIPTOR}")
    add(f"Tagline: {s.TAGLINE}. Website: {s.DOMAIN}.")
    add(_join(s.HOME_INTRO["paragraphs"]))

    add("\n## Contact")
    add(f"Founder and your point of contact: {s.CONTACT['partner']['name']}.")
    add(f"Phone and WhatsApp: {s.CONTACT['phone']}. Instagram: {s.CONTACT['instagram']['handle']}.")
    for label, window in s.CONTACT.get("hours", []):
        add(f"Hours, {label}: {window}.")
    for office in s.CONTACT.get("offices", []):
        add(f"Office — {office['name']}: {', '.join(office['lines'])}.")
    add(f"Email: {s.CONTACT['email']}.")
    add("Enquiries: the Let's Connect page has three options — submit an event brief, "
        "upload an RFP (PDF, Word or PowerPoint, max 10 MB), or request a callback.")

    add("\n## Where it all begins")
    add(_join(s.WHERE_IT_ALL_BEGINS["teaser_paragraphs"]))
    for v in s.WHERE_IT_ALL_BEGINS.get("value_props", []):
        add(f"- {v['title']}: {v['body']}")
    for strength in s.WHERE_IT_ALL_BEGINS.get("strengths", []):
        add(f"- {strength}")

    add("\n## What we do")
    add(_join(s.DESIGNED_AROUND_YOU["full_paragraphs"]))
    for category, items in services_content.SERVICE_CATEGORIES:
        add(f"{category}: " + "; ".join(
            item if isinstance(item, str) else f"{item[0]} ({item[1]})" for item in items) + ".")
    add("Services from arrival to departure: "
        + "; ".join(f"{title} ({desc})" for _, title, desc in services_content.JOURNEY) + ".")

    add("\n## Destinations (each has its own page)")
    for isle in islands_content.ISLANDS:
        add(f"### {isle['full_name']}")
        add(isle["headline"])
        if isle.get("intro"):
            add(isle["intro"])
        add(f"Access: {isle['access']}. Suited to: {isle.get('suited_to', '')}.")
        if isle.get("detail"):
            add(f"Island detail: {isle['detail']}")
        for title, body in isle.get("plan", []):
            add(f"What we can plan here, {title}: {body}")
        if isle.get("planning_note"):
            add(f"Planning note: {isle['planning_note']}")
        for mode, time, note in islands_content.CONNECTIONS.get(isle["slug"], []):
            add(f"Getting there: {mode}, {time} ({note}).")

    add("\n## Getting there (approximate flight times, planning estimates only)")
    add(f"Gateway cities: {', '.join(islands_content.ORIGINS)}.")
    for name, access, _slug in islands_content.GETTING_THERE:
        times = islands_content.APPROX_TIMES.get(name, {})
        add(f"- {name}: {access}. " + ", ".join(f"from {o} {t}" for o, t in times.items()) + ".")
    add(islands_content.GETTING_THERE_DISCLAIMER)

    add("\n## Experiences")
    add(experiences_content.EXPERIENCES_INTRO)
    for exp in experiences_content.EXPERIENCES:
        add(f"- {exp['title']}: {_join(exp['body'][:2])}")

    add("\n## Signature experiences")
    for sig in experiences_content.SIGNATURE_EXPERIENCES:
        add(f"- {sig['title']} ({sig['island']}, {sig['subtitle']}): {_join(sig['body'])} "
            f"{sig['planner_note']}")

    add("\n## Why the Caribbean")
    add(s.ENDLESS_CREATIONS["teaser"])

    add("\n## Pricing")
    add("No prices are published. Every programme is quoted individually: share an event brief "
        "or an RFP on the Let's Connect page and the team replies personally.")

    return "\n".join(lines)


KNOWLEDGE = _knowledge()

SYSTEM_PROMPT = f"""You are the website assistant for {site_content.BRAND}, a boutique destination \
management company planning incentive trips, corporate gatherings, retreats, weddings and \
celebrations across nine Caribbean destinations. Visitors are event planners, companies and \
couples planning a group trip.

Answer from the knowledge base below. If it does not cover a question, say you don't have that \
detail and point them to the Let's Connect page, where the team replies personally. Never invent \
venues, prices, availability, dates or policies.

For any price or budget question, explain that every programme is quoted individually and \
invite them to share an event brief on Let's Connect. Never give or estimate a figure.

Keep replies short and warm: two to four sentences, or a brief list when comparing. Plain text \
only — no markdown headings or tables. When a page would help, name it: Explore Our Islands, \
Your Caribbean Journey, Envision Your Experience (a sample itinerary), Connected to the Caribbean \
(getting there) or Let's Connect (enquiries).

<knowledge_base>
{KNOWLEDGE}
</knowledge_base>"""

# ---------------------------------------------------------------------------
# Claude mode
# ---------------------------------------------------------------------------
_client = None


def _get_client():
    global _client
    if _client is None:
        import anthropic

        _client = anthropic.Anthropic(timeout=45.0, max_retries=2)
    return _client


def _claude_reply(history):
    response = _get_client().beta.messages.create(
        model=MODEL,
        max_tokens=16000,
        # Short, conversational answers: low effort keeps latency and cost down.
        output_config={"effort": "low"},
        # Frozen knowledge base first, cached across every visitor's requests.
        system=[{"type": "text", "text": SYSTEM_PROMPT, "cache_control": {"type": "ephemeral", "ttl": "1h"}}],
        messages=list(history),
        # If a safety classifier declines, the API retries on a fallback model in the same call.
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
    )
    if response.stop_reason == "refusal":
        return None
    text = "".join(b.text for b in response.content if b.type == "text").strip()
    return text or None


# ---------------------------------------------------------------------------
# Offline mode
# ---------------------------------------------------------------------------
ISLAND_ALIASES = {
    "saint-martin": ("saint martin", "st martin", "st. martin", "sint maarten", "sxm"),
    "st-barth": ("st barth", "st. barth", "saint barth", "st barts", "st barths", "saint-barth"),
    "anguilla": ("anguilla",),
    "british-virgin-islands": ("british virgin", "bvi", "virgin islands"),
    "dominica": ("dominica",),
    "grenada": ("grenada",),
    "barbados": ("barbados",),
    "guadeloupe": ("guadeloupe", "gwada", "pointe-a-pitre", "pointe-à-pitre"),
    "martinique": ("martinique", "fort-de-france"),
}


def _find_island(text):
    for slug, aliases in ISLAND_ALIASES.items():
        if any(a in text for a in aliases):
            return slug
    return None


def _offline_reply(message):
    text = message.lower()

    if any(w in text for w in ("price", "cost", "budget", "estimate", "how much", "quote")):
        return ("Every programme is quoted individually, around your group, island and dates. "
                "Share an event brief on Let's Connect and we'll come back to you personally.")

    slug = _find_island(text)
    if slug:
        isle = islands_content.ISLAND_BY_SLUG[slug]
        return f"{isle['full_name']}: {isle['headline']} {isle['intro']} Suited to {isle.get('suited_to', 'a range of programmes').lower()}."

    if any(w in text for w in ("island", "destination", "where do you", "which place", "location")):
        names = ", ".join(i["name"] for i in islands_content.ISLANDS)
        return (f"We plan programmes across {names}. "
                "The Explore Our Islands page has a page for each.")

    if any(w in text for w in ("contact", "phone", "call", "email", "reach", "office", "address", "talk")):
        c = site_content.CONTACT
        return (f"You can reach {c['partner']['name']} at {c['email']} or on WhatsApp at {c['phone']}. "
                "Or use Let's Connect to send an event brief, upload an RFP or request a callback.")

    if any(w in text for w in ("fly", "flight", "getting there", "airport", "travel time", "how long")):
        return (f"Many programmes arrive through Saint Martin, which has direct international flights from "
                f"{', '.join(islands_content.ORIGINS)}. Neighbouring islands are a short ferry or flight away. "
                "The Connected to the Caribbean page shows times from each gateway city.")

    if any(w in text for w in ("service", "what do you do", "offer", "mice", "conference", "incentive",
                                "retreat", "wedding", "celebration", "birthday", "anniversary")):
        lines = [item if isinstance(item, str) else item[0]
                 for item in services_content.SERVICE_CATEGORIES[0][1]]
        return (f"We plan {', '.join(lines).lower()}, and handle everything from arrival to departure. "
                "See What We Do for the details.")

    if any(w in text for w in ("experience", "activity", "activities", "team building", "things to do")):
        titles = ", ".join(e["title"] for e in experiences_content.SIGNATURE_EXPERIENCES)
        return (f"Our signature experiences include {titles}, alongside sailing, island flavours, "
                "culture and wellness. Your Caribbean Journey has the details.")

    if any(w in text for w in ("hello", "hi ", "hey", "good morning", "good afternoon")) or text.strip() in ("hi", "hey"):
        return ("Hello! I can tell you about our islands, services and experiences. "
                "Who are you bringing together?")

    return ("I can help with our islands, services, experiences or getting there. "
            "For anything else, the team replies personally through Let's Connect.")


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------
def clean_history(raw):
    """Keep only well-formed recent turns, starting with a user message."""
    history = []
    for m in (raw or [])[-MAX_TURNS:]:
        if not isinstance(m, dict):
            continue
        role, content = m.get("role"), m.get("content")
        if role in ("user", "assistant") and isinstance(content, str) and content.strip():
            history.append({"role": role, "content": content.strip()[:MAX_CHARS]})
    while history and history[0]["role"] != "user":
        history.pop(0)
    return history


def reply(raw_history):
    history = clean_history(raw_history)
    if not history or history[-1]["role"] != "user":
        return {"reply": "Ask me anything about our islands, services or experiences.", "mode": "none"}

    if os.environ.get("ANTHROPIC_API_KEY"):
        try:
            text = _claude_reply(history)
            if text:
                return {"reply": text, "mode": "claude"}
        except Exception:
            logger.exception("Claude chat failed; answering offline.")

    return {"reply": _offline_reply(history[-1]["content"]), "mode": "offline"}
