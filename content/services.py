"""Service lines (from the catalogue), plus the immersive 12-step arrival-to-departure journey."""

# The four service lines from the catalogue ("What we do"). Items may be a
# plain name or a (name, description) pair; designed_around_you.html renders both.
SERVICE_CATEGORIES = [
    (
        "Private Groups & Destination Events",
        [
            ("Meetings & Incentives", "From leadership meetings to reward trips, we pair the right hotel or venue with time to explore and a dinner worth dressing up for."),
            ("Retreats", "Villa takeovers, working sessions, guided time outdoors and quiet moments built in for the group."),
            ("Destination Weddings", "Welcome drinks, ceremony settings, reception production and the transfers that get everyone there together."),
            ("Social Celebrations", "Birthdays, anniversaries and reunions shaped around the people you want at the table."),
        ],
    ),
    (
        "What We Handle",
        [
            "Itinerary Design",
            "Hotels & Villas",
            "Transfers",
            "Dining & Activities",
            "Supplier Coordination",
            "Event Production & Décor",
            "Entertainment & Audiovisual",
            "Branding & Signage",
            "On-site Coordination",
        ],
    ),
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
