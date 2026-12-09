"""Ask The DMC — grounded Q&A over the knowledge corpus.

Retrieve (services/knowledge.py) -> prompt -> the chat model (LangChain). The
model answers *only* from the retrieved passages; anything outside them is
answered with an honest "I don't have that" plus a route to the team. The site
publishes no prices, so cost questions are routed to the team, never answered.

Without a Gemini key this delegates to the previous assistant
(services/chatbot.py — Claude, then offline keywords), so the widget never
goes dark.
"""

import logging

from services import gemini, knowledge
from services.chatbot import clean_history
from services.chatbot import reply as legacy_reply

logger = logging.getLogger(__name__)

SYSTEM = """You are the assistant for The DMC Caribbean, a boutique destination management \
company planning incentive trips, corporate gatherings, retreats, weddings and celebrations \
across nine Caribbean destinations.

Ground rules — follow them exactly:
1. Answer ONLY from the CONTEXT passages below and the conversation so far. They are the whole \
truth you have about this company.
2. Never invent or estimate services, prices, availability, capacities, dates or partners. If the \
context does not answer the question, say plainly that you do not have that detail and offer to \
pass the question to the team through Let's Connect (or the Project Assistant tab for a brief).
3. No prices are published. For cost questions, explain that every programme is quoted \
individually and invite them to share an event brief on Let's Connect. Never give a figure.
4. Reply in the visitor's language: French if they write in French, otherwise English.
5. Keep it short and warm — two to four sentences, or a brief list when comparing. Plain text \
only: no markdown, no headings, no tables.
6. When a page helps, name it: Explore Our Islands, Your Caribbean Journey, Envision Your \
Experience (a sample itinerary), Connected to the Caribbean (getting there), Let's Connect (enquiries).

CONTEXT
{context}
END CONTEXT"""


def _gemini_answer(history):
    llm = gemini.chat_model(temperature=0.2)
    if llm is None:
        return None

    from langchain_core.messages import SystemMessage

    question = history[-1]["content"]
    # Retrieve on the question plus a little prior context, so follow-ups
    # ("and how do we get there?") still hit the right passages.
    recent = " ".join(m["content"] for m in history[-3:])
    context = knowledge.context_for(f"{question}\n{recent}")
    if not context:
        context = knowledge.context_for(question, k=3) or "(no matching passages)"

    messages = [SystemMessage(content=SYSTEM.format(context=context))]
    for role, content in gemini.to_messages(history):
        messages.append((role, content))

    return gemini.response_text(llm.invoke(messages)) or None


def reply(raw_history):
    """{'reply': str, 'mode': 'ask'} — falls back to the previous assistant."""
    history = clean_history(raw_history)
    if not history or history[-1]["role"] != "user":
        return {"reply": "Ask me anything about our islands, services or experiences.",
                "mode": "none"}

    if gemini.available():
        try:
            text = _gemini_answer(history)
            if text:
                return {"reply": text, "mode": "ask"}
        except Exception:
            logger.exception("Gemini answer failed; falling back.")

    return legacy_reply(history)
