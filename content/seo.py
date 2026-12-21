"""Search and social metadata per public page: <title>, meta description, share image.

Keyed by endpoint so base.html can fill the <head> for every page from one place;
island pages are built from content/islands.py by island_meta(). No em dashes:
titles use " · " like the rest of the site. Keep titles under ~60 characters and
descriptions under ~160 so Google shows them uncut.
"""

from content.site import BRAND, CONTACT, DESCRIPTOR, SOCIALS

# Production origin for canonical URLs, og:url, the sitemap and robots.txt.
# Overridable with SITE_URL in the environment (see config.py).
DEFAULT_SITE_URL = "https://www.dmccaribbean.com"

PAGES = {
    "main.index": {
        "title": f"{BRAND} · Caribbean DMC for Groups & Events",
        "description": (
            "Boutique Caribbean DMC for incentives, retreats, weddings and celebrations across nine "
            "islands, from Saint Martin and St. Barth to Guadeloupe and Martinique."
        ),
        "image": "island.saint-martin.hero",
    },
    "main.where_it_all_begins": {
        "title": f"Our Story · Your Caribbean Partner · {BRAND}",
        "description": (
            "Saint Martin is home to The DMC Caribbean: a local partner planners speak to directly, "
            "with the island relationships to find out what will work for your group."
        ),
        "image": "story.hero",
        "crumb": "Our Story",
    },
    "main.designed_around_you": {
        "title": f"Meetings, Incentives & Private Events · {BRAND}",
        "description": (
            "Meetings and incentives, retreats, destination weddings and social celebrations in the "
            "Caribbean, with hotels, transfers, production and on-site coordination."
        ),
        "image": "wwd.hero",
        "crumb": "What We Do",
    },
    "main.connected": {
        "title": f"Getting Here · Flights & Island Connections · {BRAND}",
        "description": (
            "How your group reaches the Caribbean: direct flights from North America, plus ferry, "
            "flight and charter links between the islands we serve."
        ),
        "image": "island.british-virgin-islands.hero",
        "crumb": "Connected",
    },
    "main.islands_index": {
        "title": f"Nine Caribbean Destinations · {BRAND}",
        "description": (
            "Saint Martin, St. Barth, Anguilla, Dominica, the BVI, Barbados, Grenada, Guadeloupe and "
            "Martinique: nine places to begin your group programme."
        ),
        "image": "island.st-barth.hero",
        "crumb": "Islands",
    },
    "main.journey": {
        "title": f"Signature Caribbean Experiences · {BRAND}",
        "description": (
            "A speedboat treasure hunt, a private perfumery atelier, stargazing in St. Barth and more "
            "Caribbean experiences for groups, retreats and wedding weekends."
        ),
        "image": "signature.treasure-hunt",
        "crumb": "Experiences",
    },
    "main.connect": {
        "title": f"Let's Connect · Tell Us What You're Planning · {BRAND}",
        "description": (
            "Tell us what you're planning. Share your brief, send an RFP or book a call, or email and "
            "message us on WhatsApp directly."
        ),
        "image": "island.anguilla.hero",
        "crumb": "Let's Connect",
    },
    "main.photo_credits": {
        "title": f"Photo Credits · {BRAND}",
        "description": "Credits and licences for the photographs of the islands used on this site.",
        "image": "island.anguilla.hero",
        "crumb": "Photo credits",
    },
}

# Ownership tokens rendered as <meta name=... content=...> in every page's <head>
# (server-rendered, so crawlers see them without JavaScript). Not secrets.
# Empty until The DMC Caribbean verifies dmccaribbean.com (Meta, Google, etc.).
SITE_VERIFICATION = {}

# Endpoints that render a public page but must not be indexed: the /inquiry/*
# POSTs re-render connect.html in place, so they borrow its copy and canonical.
ALIASES = {
    "inquiry.brief": "main.connect",
    "inquiry.rfp": "main.connect",
    "inquiry.callback": "main.connect",
}

FALLBACK = {
    "title": f"{BRAND} · Caribbean DMC for Groups & Events",
    "description": PAGES["main.index"]["description"],
    "image": "hero_poster",
}


def island_meta(island):
    """Title/description for an island page, from the island's own client copy."""
    name = island["name"]
    place = f"the {name}" if name.startswith("British") else name
    return {
        "title": f"{name} Group Travel & Events · {BRAND}",
        "description": (
            f"Plan incentives, retreats, weddings and celebrations in {place} "
            f"with {BRAND}, a boutique Caribbean DMC with local hosts on the ground."
        ),
        "image": f"island.{island['slug']}.hero",
        "crumb": name,
    }


# ---------------------------------------------------------------------------
# Structured data (JSON-LD). Only facts already published on the site: no
# ratings, reviews or opening hours. The address appears only once an office
# is listed in CONTACT; sameAs only lists real social URLs.
# ---------------------------------------------------------------------------
def organization(site_url, logo_url, island_names):
    org = {
        "@type": "TravelAgency",
        "@id": f"{site_url}/#organization",
        "name": BRAND,
        "description": f"{DESCRIPTOR}: incentives, retreats, destination weddings and celebrations.",
        "url": f"{site_url}/",
        "logo": logo_url,
        "image": logo_url,
        "email": CONTACT["email"],
        "telephone": CONTACT["phone"].replace(" ", ""),
        "areaServed": [{"@type": "Place", "name": n} for n in island_names],
        "knowsAbout": ["Destination management", "Incentive travel", "Corporate retreats",
                       "Destination weddings", "Group events"],
    }
    if CONTACT["offices"]:
        org["address"] = {"@type": "PostalAddress", "streetAddress": CONTACT["address"]}
    same_as = [s["url"] for s in SOCIALS if s["url"].startswith("http")]
    if same_as:
        org["sameAs"] = same_as
    return org


def website(site_url):
    return {
        "@type": "WebSite",
        "@id": f"{site_url}/#website",
        "url": f"{site_url}/",
        "name": BRAND,
        "publisher": {"@id": f"{site_url}/#organization"},
        "inLanguage": "en",
    }
