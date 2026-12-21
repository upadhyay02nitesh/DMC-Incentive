"""Global site copy: nav, hero, footer, contact, CTAs.

Brand copy is drawn from the client's catalogue, "The Caribbean Edit"
(The DMC Caribbean, 2026) — keep its voice and British spelling.
"""

BRAND = "The DMC Caribbean"
TAGLINE = "Come Together in the Caribbean"
DOMAIN = "dmccaribbean.com"
RFP_EMAIL = "karishmasingh@dmccaribbean.com"

CONTACT = {
    "email": RFP_EMAIL,
    # The catalogue lists one number, on WhatsApp.
    "phone": "+351 967 141 622",
    "whatsapp": "351967141622",
    "instagram": {"handle": "@the_dmc_caribbean", "url": "https://www.instagram.com/the_dmc_caribbean/"},
    # Office hours: none published yet. Add ("Label", "window") pairs to show them.
    "hours": [],
    # Portrait card under the contact list on /lets-connect.
    "partner": {
        "image": "team.portrait",
        "name": "Karishma Singh",
        "eyebrow": "Founder",
        "line": "One dedicated point of contact who knows your programme and takes care of the details on the ground.",
    },
    # No street address is published yet. Add an office ({"name", "lines", "map"})
    # to bring back the address row, the footer column and the office map.
    "offices": [],
}
CONTACT["address"] = ", ".join(CONTACT["offices"][0]["lines"]) if CONTACT["offices"] else ""

# Karishma's e-mail signature (client-supplied), used under every acknowledgement
# e-mail (services/mailer.py). Rows render as "label  value"; "url" makes a link.
EMAIL_SIGNATURE = {
    "name": "Karishma S",
    "title": "Destination Specialist",
    "rows": [
        {"label": "T", "value": "+351 967141622", "url": "tel:+351967141622"},
        {"label": "E", "value": RFP_EMAIL, "url": f"mailto:{RFP_EMAIL}"},
        {"label": "W", "value": "www.dmccaribbean.com", "url": "https://www.dmccaribbean.com", "accent": True},
        {"label": "L", "value": "Caribbean"},
    ],
}


# ---------------------------------------------------------------------------
# Website-visitor tracking (ColdIQ / websitevisitors.ai) — one script per
# domain, injected in <head> by the base template. Matched on the request host
# so each brand's traffic reaches its own account; anything else (localhost,
# preview deployments) gets no script, keeping test traffic out of the client's
# analytics. Set TRACKING_HOST in .env to force one while testing.
# Empty until The DMC Caribbean has its own tracker account.
# ---------------------------------------------------------------------------
TRACKING_SCRIPTS = {}


def tracking_script_for(host):
    """The tracking script for a request host, or "" when it is not a live domain."""
    name = (host or "").split(":")[0].strip().lower()
    if name.startswith("www."):
        name = name[4:]
    return TRACKING_SCRIPTS.get(name, "")

# "short" is the condensed header label used below ~1700px; "title" is the
# display-case label used in the full-screen menu; "image" is a
# content/media.py key previewed when the item is hovered.
NAV = [
    {"label": "Our Story", "title": "Our Story", "endpoint": "main.where_it_all_begins", "short": "Our Story", "image": "story.hero"},
    {"label": "What We Do", "title": "What We Do", "endpoint": "main.designed_around_you", "short": "What We Do", "image": "wwd.hero"},
    {"label": "Connected", "title": "Connected", "endpoint": "main.connected", "short": "Connected", "image": "island.british-virgin-islands.hero"},
    {"label": "Islands", "title": "Islands", "endpoint": "main.islands_index", "short": "Islands", "has_dropdown": True, "image": "island.st-barth.hero"},
    {"label": "Experiences", "title": "Experiences", "endpoint": "main.journey", "short": "Experiences", "image": "signature.treasure-hunt"},
]

NAV_CTA = {"label": "Let's Connect", "endpoint": "main.connect"}

DESCRIPTOR = "Destination Specialists"

# Service lines scrolled in the marquee bands (drawn from SERVICE_LINES).
MARQUEE = [
    "Meetings & Incentives",
    "Retreats",
    "Destination Weddings",
    "Social Celebrations",
    "Villa Takeovers",
    "Multi-island Programmes",
]

# Labels for the homepage figures row — the numbers are counted from content
# data in routes/main.py so they can never drift out of sync.
FACT_LABELS = {
    "destinations": ("Destinations", "Nine places to begin"),
    "gateways": ("Nonstop gateways", "Cities with direct flights to the islands"),
    "services": ("Touchpoints", "From arrival to departure"),
}

CTA_BANDS = {
    "home": "You bring your people. We'll take care of them.",
    "island": "Let's find the right island and make it feel like yours",
}

HERO = {
    "headline": "We’ll meet you in the Caribbean.",
    "sub": "From incentive trips to wedding weekends, you’ll have a local team who knows your plans and takes care of your guests.",
    "primary_cta": ("Explore the islands", "main.islands_index"),
    "secondary_cta": ("Share your brief", "main.connect"),
    "scenes": [
        ("arrival", "Arrival on the islands: a private welcome"),
        ("meeting", "Meetings and working sessions, island-side"),
        ("gala", "A dinner worth dressing up for"),
        ("island", "The islands themselves, the reason we do this"),
    ],
}

# ---------------------------------------------------------------------------
# Homepage sections (revision brief, Dec 2026)
# ---------------------------------------------------------------------------
HOME = {
    "intro_h2": "The Caribbean is home",
    "intro": "From Saint Martin, we plan incentive trips, corporate gatherings, retreats, weddings and celebrations across nine Caribbean destinations. You’ll have one local point of contact who knows your plans, brings the right people together and takes care of your guests while they’re here.",
    "contact_h2": "Your point of contact on the island",
    "contact": "Ask us what will work for your group, from the right venue to getting everyone there on time. We’ll speak to the people involved, give you a straight answer and keep you updated. If plans change on the day, you’ll know exactly who to call.",
    "contact_link": "Read our story",
    "islands_h2": "Explore the islands",
    "islands_lede": "Explore the nine Caribbean destinations where we work.",
    "wwd_h2": "What we do",
    "wwd": "We find the venue, coordinate the suppliers and make sure your guests get where they need to be. We’re there for setup, oversee the event on site and handle changes as they come up. You’ll have one person to speak to from the first site visit through the last transfer.",
    "wwd_button": "Explore our services",
    "signature_h2": "Signature Experiences",
    "signature": "Some of the best parts of a trip start with an introduction: a captain, a perfumer, a host who invites you to slow down after dark.",
    "signature_link": "See the experiences",
}

# Direct contact buttons, used near the close of pages and on /lets-connect.
CONTACT_ACTIONS = {
    "email_label": "Email us",
    "whatsapp_label": "Message us on WhatsApp",
}

# The dark closing enquiry area above the footer (partials/contact_close.html).
CLOSING = {
    "h2": "Tell us what you’re planning",
    "body": "A rough guest count and a few details are enough to start. You’ll hear back from a person, not an inbox.",
}

# ---------------------------------------------------------------------------
# Our Story (revision brief, Dec 2026)
# ---------------------------------------------------------------------------
OUR_STORY = {
    "h1": "Your Caribbean partner, on the ground",
    "intro": [
        "Saint Martin is home to The DMC Caribbean. It’s where we’ve built the relationships we draw on when a planner asks what will work for their group. We can pick up the phone, ask the right questions and find out what’s possible.",
        "We give planners a local partner they can speak to directly. Once we know your brief, we bring in the people who fit it and keep you in the loop while we get the details sorted.",
    ],
    "expect_h2": "What you can expect from us",
    "expect": [
        "We’ll listen to what matters to you and your guests. If a venue is a great fit, we’ll tell you why. If a transfer is likely to take longer than expected, we’ll say so early. When something changes, we’ll explain the options and follow through on the decision.",
        "We want you to feel looked after, too. You should know where things stand, feel comfortable asking questions and have a person here who cares how the event goes.",
    ],
    # Client feedback (Dec 2026): "too plain". Numbers, people and principles below
    # come from the catalogue ("The people behind your programme") and the copy above.
    "figures": [
        (9, "Caribbean destinations"),
        (1, "Dedicated point of contact"),
        (12, "Services, arrival to departure"),
    ],
    "people_h2": "The people behind your programme",
    "people": "You’ll work with one dedicated point of contact who knows your programme, knows who to call and takes care of the details on the ground. We work with local hosts, captains, chefs and makers to bring you into the places they love to share.",
    "people_quote": "You bring your people. We’ll take care of them.",
    "people_tiles": [
        ("story.grower", "Hosts", "A grower holding a fresh cocoa pod"),
        ("story.harbour", "Captains", "Boats moored in a turquoise bay"),
        ("story.market", "Chefs", "A market stall piled with island fruit"),
        ("story.maker", "Makers", "A craftsman weaving palm leaves on the beach"),
    ],
    "principles": [
        ("We listen first", "We’ll listen to what matters to you and your guests before we suggest anything."),
        ("We say it early", "If a venue is a great fit, we’ll tell you why. If a transfer is likely to take longer than expected, we’ll say so early."),
        ("We follow through", "When something changes, we’ll explain the options and follow through on the decision."),
        ("You’re looked after", "You should know where things stand, feel comfortable asking questions and have a person here who cares how the event goes."),
    ],
    "close_h2": "Talk to us directly",
    "close": "Email or message us on WhatsApp, and you’ll be speaking to the person who plans your programme.",
}

# ---------------------------------------------------------------------------
# What We Do page (revision brief, Dec 2026); services in content/services.py
# ---------------------------------------------------------------------------
WHAT_WE_DO = {
    # Client feedback (Dec 2026): new title, a page that feels alive rather than a list.
    "h1": "Designed around\nyour group",
    "intro": "You can come to us with a full brief or just a destination and a guest count. We’ll help you work out what’s possible, bring in the right local teams and stay with the programme through the final transfer.",
    "plan_h2": "What we plan",
    "plan_lede": "Choose the kind of gathering you have in mind.",
    "plan_cta": "Start planning",
    "handle_h2": "What we handle on the island",
    "journey_h2": "From arrival to departure",
    "journey_lede": "Every service your group meets along the way, in the order they meet it.",
}

# ---------------------------------------------------------------------------
# Connected page (revision brief, Dec 2026)
# ---------------------------------------------------------------------------
CONNECTED = {
    "h1": "Getting here",
    "intro": "Tell us where your guests are coming from and when you need everyone together. We’ll help you work through arrival airports, onward connections and transfers so the group gets where it needs to be.",
    "map_h2": "Choose an island",
    "map_hint": "Select an island by name or on the map to see how your guests get there.",
    "arrivals_link": "Ask us about group arrivals",
    "schedules_link": "Check current schedules",
    "disclaimer": "Routes and times are a planning guide. Services change by season, so we confirm every leg when we plan your arrivals.",
}

# ---------------------------------------------------------------------------
# Homepage intro# ---------------------------------------------------------------------------
# Homepage intro
# ---------------------------------------------------------------------------
HOME_INTRO = {
    "h2": "The Caribbean we call home, and the people who will take care of yours",
    "paragraphs": [
        "We're The DMC Caribbean, a boutique destination management company. We plan incentive trips, corporate gatherings, retreats, weddings and celebrations across nine Caribbean destinations.",
        "You'll work with one dedicated point of contact who knows your programme, knows who to call and takes care of the details on the ground.",
        "We work with local hosts, captains, chefs and makers to bring you into the places they love to share.",
    ],
    "pull_quote": "You bring your people. We'll take care of them.",
}

# ---------------------------------------------------------------------------
# WHERE IT ALL BEGINS
# ---------------------------------------------------------------------------
WHERE_IT_ALL_BEGINS = {
    "kicker": "WHERE IT ALL BEGINS",
    "h2": "Your people on the islands",
    "teaser_paragraphs": [
        "We're The DMC Caribbean, a boutique destination management company in the heart of the islands. We plan incentive trips, corporate gatherings, retreats, weddings and celebrations across nine Caribbean destinations.",
        "You'll work with one dedicated point of contact who knows your programme, knows who to call and takes care of the details on the ground.",
        "We work with local hosts, captains, chefs and makers to bring you into the places they love to share.",
    ],
    "full_h2": "The people behind your programme",
    "full_paragraphs": [
        "At **The DMC Caribbean**, we plan incentive trips, corporate gatherings, retreats, weddings and celebrations across nine Caribbean destinations.",
        "You'll work with **one dedicated point of contact** who knows your programme, knows who to call and takes care of the details on the ground. We work with local hosts, captains, chefs and makers to bring you into the places they love to share.",
        "From a leadership meeting to a wedding weekend, every programme is shaped around your people, the island that suits them and the moments you want them to remember.",
    ],
    "value_props": [
        {
            "title": "Exceptional Care",
            "body": "We approach every programme with warmth and attention, from the first conversation to the final farewell.",
        },
        {
            "title": "Local Hands",
            "body": "Hosts, captains, chefs and makers who know their island and love to share it with your group.",
        },
        {
            "title": "One Point of Contact",
            "body": "One person who knows your programme, knows who to call and takes care of the details on the ground.",
        },
        {
            "title": "Made Yours",
            "body": "We find the right island for your people and shape every day around them, so it feels like yours.",
        },
    ],
    "strengths": [
        "Firsthand knowledge of nine Caribbean destinations, from Saint Martin and St. Barth to Guadeloupe and Martinique.",
        "One dedicated point of contact for your whole programme, before you arrive and on the ground.",
        "A trusted circle of local hosts, captains, chefs and makers across the islands.",
        "Itinerary design, hotels and villas, transfers, dining and activities, coordinated by one team.",
        "Event production, décor, entertainment, audiovisual, branding and signage, delivered on site.",
    ],
    "closer": "You bring your people. We'll take care of them.",
}

# ---------------------------------------------------------------------------
# Explore Our Caribbean (homepage destination section)
# ---------------------------------------------------------------------------
EXPLORE_OUR_CARIBBEAN = {
    "h2": "Nine places to begin",
    "lede": "From the two sides of Saint Martin to the volcanic horizons of Martinique, each island brings its own pace, flavour and setting for your group.",
    "pull_quote": "We'll find the right island and make it feel like yours.",
    "note": "Our local hosts, captains, chefs and makers bring you into the places they love to share.",
    "closer": "Wherever the journey takes you, your guests will be welcomed with genuine Caribbean warmth.",
}

# ---------------------------------------------------------------------------
# DESIGNED AROUND YOU / WHAT WE DO
# ---------------------------------------------------------------------------
DESIGNED_AROUND_YOU = {
    "kicker": "WHAT WE DO",
    "h3": "Private groups and destination events",
    "teaser": "Meetings and incentives, retreats, destination weddings and social celebrations: we pair the right hotel or venue with time to explore and a dinner worth dressing up for.",
    "full_h2": "What we do",
    "full_paragraphs": [
        "From leadership meetings to reward trips, villa retreats to wedding weekends, we plan private groups and destination events across nine Caribbean islands.",
        "We handle itinerary design, hotels and villas, transfers, dining, activities and supplier coordination, along with event production, décor, entertainment, audiovisual, branding, signage and on-site coordination.",
    ],
}

# ---------------------------------------------------------------------------
# ENDLESS CREATIONS
# ---------------------------------------------------------------------------
ENDLESS_CREATIONS = {
    "kicker": "WHY CHOOSE THE CARIBBEAN",
    "h2": "Endless Creations",
    "teaser": "The Caribbean is far more than a destination: it is a vibrant collection of islands where natural beauty, rich cultures and modern elegance come together, creating endless possibilities for inspiration, discovery and connection.",
    "story_h3": "Your Caribbean Story",
    "story_paragraphs": [
        "Sail between hidden coves. Dine beneath the stars. Discover vibrant island traditions. Celebrate beside the sea. Connect with local communities. Share moments that your guests will remember long after they return home.",
        "Every programme we plan is shaped around your people, your purpose and the feeling you want to create, bringing together authentic island character and refined execution.",
    ],
    "region_h2": "One Region. Endless Possibilities.",
    "region_paragraphs": [
        "The Caribbean is more than a collection of beautiful islands. It is a world of contrasts, where French, Dutch, British and Creole influences meet, landscapes transform, and every journey carries its own rhythm.",
        "With direct air access from North America and Europe, and easy connections between neighbouring islands by boat, the region offers extraordinary possibilities for incentives, retreats, weddings and multi-island programmes.",
        "Here, business feels more human, celebrations feel more meaningful, and every shared experience brings people closer together.",
    ],
}

# ---------------------------------------------------------------------------
# TESTIMONIALS (homepage carousel) — empty until The DMC Caribbean supplies
# real client quotes; the section is hidden while the list is empty.
# Shape: {"quote", "name", "role"}.
# ---------------------------------------------------------------------------
TESTIMONIALS = {
    "kicker": "WHAT OUR CLIENTS SAY",
    "h2": "Trusted to Deliver, Time After Time",
    "quotes": [],
}

# ---------------------------------------------------------------------------
# ENVISION YOUR EXPERIENCE
# ---------------------------------------------------------------------------
ENVISION = {
    "h2": "Your Vision, Brought to Life",
    "paragraphs": [
        "Every Caribbean programme begins with an idea: who you're bringing together, and what you're dreaming up.",
        "From the first arrival to the final farewell, explore how a few days on the islands could unfold, then tell us about your group and we'll find the right island for it.",
    ],
    "itinerary_subhead": "What a five-day Caribbean programme could look like",
}

# ---------------------------------------------------------------------------
# LET'S CONNECT
# ---------------------------------------------------------------------------
CONNECT = {
    "h1": "Tell us what you’re planning",
    "intro": "If you already have a brief, send it over. If you’re still deciding on an island or working out the dates, tell us where you are in the process. A rough guest count and a few details are enough to start.",
    "tabs": {"brief": "Share your brief", "rfp": "Send an RFP", "call": "Book a call"},
    "h2": "See you on the islands",
    "paragraphs": [
        "Thank you for spending a little time in our corner of the Caribbean. We'd love to hear who you're bringing together and what you're dreaming up.",
        "Drop me a note when you're ready. We'll find the right island and make it feel like yours.",
    ],
    "form_intro": "Tell us who you're bringing together and what you're dreaming up. Whether it's an incentive, a retreat, a wedding or a celebration, we'll find the right island and make it feel like yours.",
}

# Social profiles. Drop an entry to hide its icon.
SOCIALS = [
    {"name": "Instagram", "url": CONTACT["instagram"]["url"], "icon": "instagram"},
]

FOOTER = {
    "tagline": TAGLINE,
    "invite": "You bring your people. We'll take care of them.",
}
