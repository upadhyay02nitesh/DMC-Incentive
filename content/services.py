"""Service lines (from the catalogue), plus the immersive 12-step arrival-to-departure journey."""

# Revision brief (Dec 2026). PLAN: the four event types, each with the anchor id
# the homepage links to on /designed-around-you. HANDLE: what we manage locally.
PLAN = [
    ("meetings-incentives", "Meetings & Incentives", "We source hotels and meeting spaces, arrange group activities, and coordinate dinners, gala evenings and event production."),
    ("corporate-retreats", "Corporate Retreats", "We find the right villa or hotel and arrange working sessions, shared meals and experiences that give the team time together."),
    ("destination-weddings", "Destination Weddings", "We work with couples and their planners on venues, guest logistics, welcome events, décor and production through the farewell."),
    ("private-celebrations", "Private Celebrations", "We bring together the venue, private dining, entertainment and guest arrangements for birthdays, anniversaries and reunions."),
]

HANDLE = [
    ("Venues and stays", "Hotel room blocks, villas, meeting spaces, event venues and supplier sourcing."),
    ("Guest logistics", "Flight and transfer planning, airport welcomes, ground transport, ferries and private charters."),
    ("Experiences and production", "Dining, activities, décor, entertainment, audiovisual, branding and signage."),
    ("On-site coordination", "Supplier briefings, guest requirements, event timing and last-minute changes. Your dedicated contact keeps you informed and coordinates the team on the ground."),
]

# Same content as (heading, [(name, description)]) for the assistant's knowledge.
SERVICE_CATEGORIES = [
    ("What we plan", [(title, body) for _, title, body in PLAN]),
    ("What we handle on the island", HANDLE),
]

JOURNEY = [
    ("01", "Airport Welcome", "Meet & greet and seamless private transfers on arrival."),
    ("02", "Transportation", "Ground, ferry and charter logistics between islands."),
    ("03", "Meetings & Conferences", "Venues and full production for the working sessions."),
    ("04", "Activities & Team Building", "Curated experiences suited to the group and island."),
    ("05", "Private Boats & Yachts", "Charter excursions and on-water experiences."),
    ("06", "Decoration & Event Design", "Theming and production for every occasion."),
    ("07", "Audiovisual & Production", "Technical delivery for meetings and events."),
    ("08", "Restaurants & Private Dining", "From casual island fare to private chef dinners."),
    ("09", "Entertainment", "Live music, local performers, and evening programming."),
    ("10", "Gifting", "Locally sourced gifts and amenities, from island chocolate to hand-painted keepsakes."),
    ("11", "On-site Management", "Our team present throughout, start to finish."),
    ("12", "Departure Assistance", "Smooth transfers and send-off for every traveller."),
]

JOURNEY_SECTION = {
    "kicker": "WHAT WE HANDLE",
    "h2": "A journey from arrival to departure",
    "lede": "Scroll to see every service woven into the programme, in the order your group experiences it.",
}
