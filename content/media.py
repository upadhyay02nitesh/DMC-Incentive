"""Single registry for every image/video URL used across the site.

Swapping in real client photography later is a one-file change: replace the
paths below (and drop matching files under static/) — no template changes
needed. See services/scripts/fetch_curated_images.py for how stock imagery is sourced.
"""

from flask import url_for

ISLAND_SLUGS = [
    "saint-martin",
    "st-barth",
    "anguilla",
    "british-virgin-islands",
    "dominica",
    "grenada",
    "barbados",
    "guadeloupe",
    "martinique",
]

EXPERIENCE_SLUGS = [
    "curated-experiences",
    "caribbean-legacy",
    "island-flavors",
    "across-sand-and-sea",
    "crafted-in-the-caribbean",
    "unique-team-building-experiences",
    "quiet-island-moments",
    "the-art-of-execution",
    "sustainability-and-authenticity",
]

MEDIA = {
    # Real client brand mark (static/img/brand/, cut from the logo on the cover of
    # the catalogue "The Caribbean Edit"): logo-full is the sun + wordmark lockup,
    # logo-full-light the same shape in Porcelain Ivory for dark grounds (footer);
    # logo-mark is the sun alone (header, beside the text wordmark; favicon source).
    "brand.logo": "img/brand/logo-full.png",
    "brand.logo_light": "img/brand/logo-full-light.png",
    "brand.mark": "img/brand/logo-mark.png",
    "hero_video": "video/hero.mp4",
    "hero_video_webm": "video/hero.webm",
    "hero_poster": "img/hero-poster.jpg",
    "hero_scene_1": "img/hero/scene-1.jpg",
    "hero_scene_2": "img/hero/scene-2.jpg",
    "hero_scene_3": "img/hero/scene-3.jpg",
    "hero_scene_4": "img/hero/scene-4.jpg",
    "fallback": "img/fallback.jpg",
    # Revision brief (Dec 2026) slots. Placeholders until approved photography
    # arrives: replace the files, the keys stay the same.
    "home.intro.wide": "img/experiences/the-art-of-execution/3.jpg",   # event setting: a table being set
    "home.intro.detail": "img/home/intro-detail.jpg",                   # a local host or supplier at work
    "home.contact": "img/home/contact.jpg",                             # bright editorial island photo
    "wwd.hero": "img/experiences/caribbean-legacy/3.jpg",  # a seaside terrace set for a group dinner
    # What We Do: one photograph per event type (services.PLAN anchors) and per HANDLE row.
    "wwd.plan.meetings-incentives": "img/experiences/the-art-of-execution/4.jpg",
    "wwd.plan.corporate-retreats": "img/experiences/unique-team-building-experiences/3.jpg",
    "wwd.plan.destination-weddings": "img/experiences/the-art-of-execution/3.jpg",
    "wwd.plan.private-celebrations": "img/experiences/the-art-of-execution/1.jpg",
    "wwd.handle.1": "img/experiences/curated-experiences/2.jpg",
    "wwd.handle.2": "img/experiences/unique-team-building-experiences/5.jpg",
    "wwd.handle.3": "img/experiences/the-art-of-execution/5.jpg",
    "wwd.handle.4": "img/experiences/the-art-of-execution/2.jpg",
    "story.hero": "img/islands/saint-martin/the-island.jpg",            # wide editorial, Saint Martin
    "story.detail": "img/story/detail.jpg",                             # local partner / people at work
    # Signature experiences — client photography from the catalogue.
    "signature.treasure-hunt": "img/signature/treasure-hunt.jpg",
    "signature.scent-atelier": "img/signature/scent-atelier.jpg",
    "signature.stargazing": "img/signature/stargazing.jpg",
    # Our Story: client catalogue photographs of island people and places.
    "story.market": "img/story/market.jpg",
    "story.maker": "img/story/maker.jpg",
    "story.grower": "img/story/grower.jpg",
    "story.harbour": "img/story/harbour.jpg",
    "story.window": "img/story/window.jpg",
    # Experiences page cover (client feedback, Dec 2026: "change the cover picture").
    "signature.cover": "img/experiences/across-sand-and-sea/2.jpg",
    # Real client photo (not stock) — the contact portrait on /lets-connect.
    "team.portrait": "img/team/portrait.png",
    # Chat widget avatar (header + every assistant reply), cropped from the client's cut-out portrait.
    "team.chat": "img/team/chat-avatar.png",
}

# Island hero + card + 3 panel images each. Cards (and Guadeloupe/Martinique
# panels) are client photography from the catalogue; the rest is curated stock.
for slug in ISLAND_SLUGS:
    MEDIA[f"island.{slug}.hero"] = f"img/islands/{slug}/hero.jpg"
    MEDIA[f"island.{slug}.card"] = f"img/islands/{slug}/card.jpg"
    MEDIA[f"island.{slug}.the-island"] = f"img/islands/{slug}/the-island.jpg"
    MEDIA[f"island.{slug}.gastronomy"] = f"img/islands/{slug}/gastronomy.jpg"
    MEDIA[f"island.{slug}.experiences"] = f"img/islands/{slug}/experiences.jpg"
    # Extra photographs of the island itself (Wikimedia Commons, credited on /photo-credits),
    # used by the island page's cards instead of generic stock.
    for _n in (1, 2, 3):
        MEDIA[f"island.{slug}.real-{_n}"] = f"img/islands/{slug}/real-{_n}.jpg"

# Experience gallery — 6 images per category
for slug in EXPERIENCE_SLUGS:
    for i in range(1, 7):
        MEDIA[f"experience.{slug}.{i}"] = f"img/experiences/{slug}/{i}.jpg"

# Signature experience galleries: client catalogue photos, static/img/signature/<slug>/<n>.jpg.
for _slug in ("speedboat-treasure-hunt", "private-perfume-atelier", "an-evening-under-the-stars"):
    for _i in (1, 2, 3):
        MEDIA[f"signature.{_slug}.{_i}"] = f"img/signature/{_slug}/{_i}.jpg"

# Itinerary day images
for i in range(1, 6):
    MEDIA[f"itinerary.day{i}"] = f"img/itinerary/day{i}.jpg"


def img(key, fallback_key="fallback"):
    """Return a static URL for a media key, falling back gracefully if missing."""
    path = MEDIA.get(key) or MEDIA.get(fallback_key)
    return url_for("static", filename=path)
