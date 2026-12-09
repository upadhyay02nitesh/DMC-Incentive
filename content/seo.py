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
        "title": f"Our Story · Your People on the Islands · {BRAND}",
        "description": (
            "The DMC Caribbean is a boutique destination management company: one dedicated point of "
            "contact, and local hosts, captains, chefs and makers across nine islands."
        ),
        "image": "island.saint-martin.the-island",
        "crumb": "Where It All Begins",
    },
    "main.designed_around_you": {
        "title": f"Incentives, Retreats & Destination Weddings · {BRAND}",
        "description": (
            "Meetings and incentives, retreats, destination weddings and social celebrations in the "
            "Caribbean, with hotels, transfers, production and on-site coordination."
        ),
        "image": "island.barbados.the-island",
        "crumb": "What We Do",
    },
    "main.connected": {
        "title": f"Caribbean Air Access & Direct Flights · {BRAND}",
        "description": (
            "How your group reaches the Caribbean: direct flights from North America, plus ferry, "
            "flight and charter links between the islands we serve."
        ),
        "image": "island.british-virgin-islands.hero",
        "crumb": "Connected to the Caribbean",
    },
    "main.islands_index": {
        "title": f"Nine Caribbean Destinations · {BRAND}",
        "description": (
            "Saint Martin, St. Barth, Anguilla, Dominica, the BVI, Barbados, Grenada, Guadeloupe and "
            "Martinique: nine places to begin your group programme."
        ),
        "image": "island.st-barth.hero",
        "crumb": "Explore Our Islands",
    },
    "main.journey": {
        "title": f"Signature Caribbean Experiences · {BRAND}",
        "description": (
            "A speedboat treasure hunt, a private perfumery atelier, stargazing in St. Barth and more "
            "Caribbean experiences for groups, retreats and wedding weekends."
        ),
        "image": "signature.treasure-hunt",
        "crumb": "Your Caribbean Journey",
    },
    "main.endless_creations": {
        "title": f"Why the Caribbean for Groups & Events · {BRAND}",
        "description": (
            "Why choose the Caribbean for incentives, retreats and celebrations: direct air access, "
            "easy island connections, rich cultures and unforgettable settings."
        ),
        "image": "island.grenada.experiences",
        "crumb": "Endless Creations",
    },
    "main.envision": {
        "title": f"Sample Caribbean Itinerary · {BRAND}",
        "description": (
            "See how a five-day Caribbean programme could unfold, from a private welcome to a gala "
            "evening, then tell us about your group."
        ),
        "image": "itinerary.day4",
        "crumb": "Envision Your Experience",
    },
    "main.connect": {
        "title": f"Contact Us · Event Brief & RFP · {BRAND}",
        "description": (
            "Tell us who you're bringing together. Share an event brief, upload an RFP or request a "
            "callback, and we'll find the right island for your group."
        ),
        "image": "island.anguilla.hero",
        "crumb": "Let's Connect",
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
