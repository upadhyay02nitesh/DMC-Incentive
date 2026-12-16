"""9 destination pages + access tables. Order on page follows the catalogue
("The Caribbean Edit"): Saint Martin, St. Barth, Anguilla, Dominica, British Virgin
Islands, Barbados, Grenada, Guadeloupe, Martinique."""

# Visual centre of the regional map (rings, glow) — a fixed point, not an island.
# No island is labelled a "hub" on this site.
MAP_CENTER = {"x": 455, "y": 190}

ISLANDS = [
    {
        "slug": "saint-martin",
        "name": "Saint Martin",
        "full_name": "Saint Martin / Sint Maarten",
        "headline": "Two sides, one extraordinary table.",
        "intro": (
            "Start with a market morning in Marigot, linger over lunch in Grand Case, then watch the light fade from a beach on the Dutch side. The island's French, Dutch and Caribbean influences give groups plenty to discover in a single stay."
        ),
        "access": "International Direct Flights & Inter-Island Connection",
        "suited_to": "Meetings & Incentives, Weddings & Celebrations",
        "gateway": {"label": "From USA", "value": "Direct 4h"},
        # Catalogue ("The Caribbean Edit"): island detail, what we can plan here, planning note.
        "detail": "One island is shared by France and the Kingdom of the Netherlands.",
        "plan": [
            ("Meetings & incentives", "Pair a resort meeting with a French-side culinary afternoon or a private sailing day."),
            ("Weddings & celebrations", "Bring everyone together for a Grand Case welcome dinner, then stage a beachfront ceremony and reception."),
        ],
        "planning_note": "Keep guests on one side for back-to-back events and allow extra time for cross-island transfers.",
        "map": {"x": 455, "y": 190, "label": "left", "land": [(0, 0, 9, 6.5, -10)]},
        "panels": {
            "the-island": [
                "Two nations, one island: French elegance on one side, Dutch energy on the other, and a shared spirit of hospitality throughout.",
                "Saint Martin is where most programmes begin: private terminal welcomes, easy access, and venues suited to everything from an intimate retreat to a full-scale conference.",
            ],
            "gastronomy": [
                "From beachfront grills to refined French tables, dining here moves easily between casual and elevated.",
                "A single evening can carry your group from a toes-in-the-sand lunch to a formal gala without ever feeling like a compromise.",
            ],
            "experiences": [
                "Sail to nearby islets, explore both sides of the border in an afternoon, or gather for a sunset catamaran cruise.",
                "Saint Martin rewards groups who want variety without complexity: everything is close, and everything connects.",
            ],
        },
        "cards": {
            "the-island": [
                {"label": "Culture", "title": "French Side", "body": "Cobblestone streets, boutique shopping, and a distinctly European pace in Marigot and Grand Case. Sidewalk cafés and open-air markets give this half of the island a slower, more deliberate rhythm."},
                {"label": "Culture", "title": "Dutch Side", "body": "Philipsburg's boardwalk energy, casinos, and cruise-port buzz on the Sint Maarten side. A livelier counterpoint to the French quarter, with duty-free shopping and beachfront bars steps from the pier."},
                {"label": "Leisure", "title": "Simpson Bay", "body": "The island's social hub, with marinas, beach bars, and easy access to nightlife. Superyachts line the lagoon here, and the drawbridge opening is a daily spectacle worth timing a happy hour around."},
                {"label": "Discovery", "title": "Two Nations, One Border", "body": "An open land border lets groups move between French and Dutch territory without ever showing a passport. Half-day tours pair the crossing with stops at historic monuments on each side."},
            ],
            "gastronomy": [
                {"label": "Culinary", "title": "Grand Case Lolos", "body": "Open-air BBQ shacks serving some of the best grilled seafood in the Caribbean. Known as the island's 'gourmet capital,' Grand Case's waterfront row of lolos turns a casual dinner into an event."},
                {"label": "Culinary", "title": "French Fine Dining", "body": "Award-winning tables bringing Michelin-trained technique to island ingredients. Expect tasting menus built around fresh-caught fish, French wine pairings, and service that matches any Paris address."},
                {"label": "Culinary", "title": "Beach Club Lunches", "body": "Toes-in-the-sand dining with a view, perfect for a relaxed working lunch. Long tables set directly on the beach make it easy to move a meeting outdoors without losing momentum."},
                {"label": "Culinary", "title": "Rum & Cocktail Terraces", "body": "Sunset terraces pour rum flights and island-inflected cocktails with a view over the lagoon or the Caribbean Sea. A natural close to a day of meetings or an easy start to an evening gala."},
            ],
            "experiences": [
                {"label": "Adventure", "title": "Catamaran Day Sail", "body": "A full-day sail with snorkeling stops and a sunset return into the lagoon. Crewed charters can host anywhere from a small executive group to a full incentive programme."},
                {"label": "Adventure", "title": "Sunset Sailing & Nightlife", "body": "Evening cruises time their return to catch the sky turning gold over the water, before groups head ashore to Simpson Bay's bars and live-music venues."},
                {"label": "Leisure", "title": "Orient Bay Beach Day", "body": "A dedicated beach day with water sports and beachfront group dining. Kayaks, paddleboards, and jet skis are all on hand for teams who want an active afternoon."},
                {"label": "Adventure", "title": "Water Sports Adventure", "body": "Kite surfing, parasailing, and jet-ski tours cluster around the island's calmer bays, an easy way to add an adrenaline element to an otherwise relaxed itinerary."},
            ],
        },
    },
    {
        "slug": "st-barth",
        "name": "St. Barth",
        "full_name": "St. Barth",
        "headline": "Harbourside energy, hillside privacy.",
        "intro": (
            "Red roofs gather around Gustavia's harbour, while hillside villas and quiet coves make it easy to slip away. St. Barth suits groups that want impeccable hospitality, a little glamour and room to make the destination their own."
        ),
        "access": "International Direct Flight & Inter-Island Connection (flight & boat via SXM)",
        "suited_to": "Executive Retreats, Weddings & Celebrations",
        "gateway": {"label": "From USA", "value": "Direct 4h"},
        # Catalogue ("The Caribbean Edit"): island detail, what we can plan here, planning note.
        "detail": "Gustavia takes its name from Sweden's King Gustav III, a reminder of the island's Swedish period.",
        "plan": [
            ("Executive retreats", "Take over a villa for strategy sessions, a chef's dinner and an evening of stargazing."),
            ("Weddings & celebrations", "Build a weekend around a harbour welcome, a villa reception and a farewell beach lunch."),
        ],
        "planning_note": "Match the villa, venue and arrival windows early, especially when guests are connecting via Saint Martin.",
        "map": {"x": 525, "y": 222, "label": "right", "land": [(0, 0, 6.5, 3.2, -15)]},
        "panels": {
            "the-island": [
                "Understated luxury defines St Barth: chic without excess, private without being distant.",
                "Villas and boutique hotels here are built for small, high-value groups who want privacy alongside polish.",
            ],
            "gastronomy": [
                "French culinary tradition meets Caribbean ingredients, served in some of the region's most exclusive rooms.",
                "Expect refined tasting menus, quiet beach clubs, and dinners that feel personally curated for your group.",
            ],
            "experiences": [
                "Charter a yacht for the day, discover secluded coves, or close the evening with a sunset gathering above the harbour.",
                "Every experience here is scaled for intimacy: St Barth is where smaller groups feel exceptionally looked after.",
            ],
        },
        "cards": {
            "the-island": [
                {"label": "Culture", "title": "Gustavia Harbour", "body": "The island's chic capital, with designer boutiques, cafes, and superyachts at anchor. Red-roofed buildings and a duty-free waterfront give the harbour an unmistakably French Riviera feel."},
                {"label": "Leisure", "title": "Private Villas", "body": "Some of the Caribbean's most exclusive rental estates, built for total privacy. Infinity pools and hilltop views make villas here a venue in their own right, not just accommodation."},
                {"label": "Nature", "title": "Shell Beach", "body": "A quiet cove just steps from town, ideal for an easy afternoon break. Shallow, calm water and a beachfront bar make it a favourite for a low-key group gathering."},
                {"label": "Leisure", "title": "St. Jean Bay", "body": "The island's most photographed stretch of sand, framed by boutique hotels and the small-plane runway that skims just above the beach."},
            ],
            "gastronomy": [
                {"label": "Culinary", "title": "Nikki Beach", "body": "Iconic beachfront dining and entertainment in one of St Barth's signature settings. Daytime lunches slide easily into a full evening of music and champagne."},
                {"label": "Culinary", "title": "French Bistros", "body": "Intimate dining rooms serving refined French cuisine with island ingredients. Many seat only a handful of tables, making a full buyout simple for smaller groups."},
                {"label": "Culinary", "title": "Private Chef Villas", "body": "In-villa dining experiences tailored entirely to your group. A private chef can shape a full week of menus around dietary needs, group size, and occasion."},
                {"label": "Culinary", "title": "Wine Cellar Tastings", "body": "Several of the island's top restaurants keep serious wine cellars, and private tastings can be arranged for groups who want a quieter, seated evening."},
            ],
            "experiences": [
                {"label": "Adventure", "title": "Yacht Charters", "body": "Full or half-day charters exploring the island's coves and neighbouring cays. Crewed sailing or motor yachts scale easily from an executive pair to a full incentive group."},
                {"label": "Leisure", "title": "Sunset Cocktails", "body": "Harbourside gatherings timed to the island's famous sunsets, with Gustavia's hillside bars offering some of the best vantage points in the Caribbean."},
                {"label": "Culture", "title": "Boutique Shopping Tour", "body": "A guided walk through Gustavia's designer storefronts, pairing retail therapy with the island's laid-back luxury atmosphere."},
                {"label": "Wellness", "title": "Spa & Wellness Retreats", "body": "Hilltop spas and hotel wellness centres offer private group sessions, a quiet counterpoint to a programme built around sailing and sun."},
            ],
        },
    },
    {
        "slug": "anguilla",
        "name": "Anguilla",
        "full_name": "Anguilla",
        "headline": "White sand and a slower rhythm.",
        "intro": (
            "Long, pale beaches and low-key hospitality make Anguilla feel instantly familiar. Spend an afternoon on Shoal Bay, take a boat out to a sandy cay or end the day with live music on Rendezvous Bay."
        ),
        "access": "International Direct Flight & Inter-Island Connection (flight & boat via SXM)",
        "suited_to": "Retreats & Incentives, Weddings & Celebrations",
        "gateway": {"label": "From USA", "value": "Direct 4h"},
        # Catalogue ("The Caribbean Edit"): island detail, what we can plan here, planning note.
        "detail": "The Dune Preserve on Rendezvous Bay is the beachside music venue founded by Anguillian musician Bankie Banx.",
        "plan": [
            ("Retreats & incentives", "Build in a quiet beachfront working session and reward the group with a private sail or a barefoot lunch."),
            ("Weddings & celebrations", "Plan a beach ceremony followed by a villa dinner featuring Anguillian musicians."),
        ],
        "planning_note": "Coordinate ferry or flight arrivals with hotel transfers and time on the water.",
        "map": {"x": 430, "y": 128, "label": "left", "land": [(0, 0, 15, 3.6, -22)]},
        "panels": {
            "the-island": [
                "Anguilla trades spectacle for serenity: some of the Caribbean's finest beaches, without the crowds.",
                "It is the island for groups who want elegance to feel effortless, and quiet to feel intentional.",
            ],
            "gastronomy": [
                "Barefoot dining at its most refined: feet in the sand, plates that rival any city restaurant.",
                "Local seafood, open-air kitchens, and sunset tables make every meal an occasion.",
            ],
            "experiences": [
                "Morning wellness sessions on the beach, afternoon sailing between coves, and gala dinners under open sky.",
                "Anguilla is built for programmes that want to slow down without losing sophistication.",
            ],
        },
        "cards": {
            "the-island": [
                {"label": "Nature", "title": "Shoal Bay", "body": "Consistently ranked among the world's best beaches, with powder-white sand and calm water. A handful of low-key beach bars keep the setting relaxed rather than crowded."},
                {"label": "Leisure", "title": "Villa Estates", "body": "Sprawling private villas designed for groups who want space and privacy, many with private pools, chef's kitchens, and staff who can run an entire programme on-site."},
                {"label": "Nature", "title": "Meads Bay", "body": "A postcard stretch of coastline lined with boutique resorts, its calm, shallow water making it a natural setting for a beachfront welcome reception."},
                {"label": "Culture", "title": "Island Harbour", "body": "A working fishing village on the island's quieter east end, where traditional wooden boats and local fish shacks offer a more authentic side of Anguilla."},
            ],
            "gastronomy": [
                {"label": "Culinary", "title": "Beach Grills", "body": "Casual, barefoot dining with some of the best seafood on the island. Grilled crayfish and fresh-caught snapper are local specialties worth building a menu around."},
                {"label": "Culinary", "title": "Sunset Tables", "body": "Refined dinners set right at the waterline as the sun goes down, blending fine-dining plating with the informality of dining with your feet in the sand."},
                {"label": "Culinary", "title": "Rum Tastings", "body": "A guided tasting through the island's local rum traditions, led by bartenders who can also design a signature cocktail for your group's closing event."},
                {"label": "Culinary", "title": "Private Beach Dinners", "body": "Fully staged dinners on a private stretch of sand, with lighting, linens, and a custom menu built around the day's catch."},
            ],
            "experiences": [
                {"label": "Adventure", "title": "Sailing to Prickly Pear", "body": "A day-trip by boat to a secluded nearby cay for swimming and lunch, with the boat itself doubling as a floating base for the group all day."},
                {"label": "Wellness", "title": "Sunrise Yoga", "body": "Beachfront sessions timed to the calm of early morning, a gentle way to open a conference day before the agenda begins."},
                {"label": "Culture", "title": "Barefoot Gala", "body": "An elegant evening event staged directly on the sand, pairing formal service and lighting with the relaxed spirit that defines Anguilla."},
                {"label": "Wellness", "title": "Spa Rituals", "body": "Treatments drawing on island botanicals and sea-salt scrubs, offered beachside or in-villa for a quieter counterpoint to an active itinerary."},
            ],
        },
    },
    {
        "slug": "british-virgin-islands",
        "name": "British Virgin Islands",
        "full_name": "British Virgin Islands",
        "headline": "A different island at every anchorage.",
        "intro": (
            "From the bays of Tortola to the granite shores of Virgin Gorda, the British Virgin Islands are best discovered with time on the water. Land and sea can be woven into a single programme, with each stop feeling like its own occasion."
        ),
        "access": "International Direct Flight & Inter-Island Connection",
        "suited_to": "Incentives & Retreats, Weddings & Celebrations",
        "gateway": {"label": "From USA", "value": "Direct 3h"},
        # Catalogue ("The Caribbean Edit"): island detail, what we can plan here, planning note.
        "detail": "The Baths on Virgin Gorda are formed by giant granite boulders that shelter pools and narrow passages.",
        "plan": [
            ("Incentives & retreats", "Build a private sailing day around snorkel stops, an island lunch or a light team challenge."),
            ("Weddings & celebrations", "Host a resort ceremony and make a private catamaran outing part of the wedding weekend."),
        ],
        "planning_note": "Plan the programme around boat capacities, sea conditions and the timing of inter-island transfers.",
        "map": {"x": 245, "y": 160, "label": "left", "land": [(-18, 3, 6, 2.8, -8), (-5, 0, 7, 3, -5), (7, -2, 4, 2.2, 5), (17, -3, 4.5, 2.4, 12)]},
        "panels": {
            "the-island": [
                "An archipelago rather than a single island: the BVI is built for groups who want to move between anchorages.",
                "Private islands, protected harbours, and a sailing culture that runs generations deep.",
            ],
            "gastronomy": [
                "Beachfront bars and waterfront restaurants set the tone: relaxed, social, and built around the water.",
                "Many of the best meals here happen dockside, straight off the boat.",
            ],
            "experiences": [
                "Charter a fleet for a private regatta, hop between islands by day, and gather for beachfront dinners by night.",
                "Few destinations in the Caribbean reward a sailing-based programme as naturally as the BVI.",
            ],
        },
        "cards": {
            "the-island": [
                {"label": "Culture", "title": "Tortola", "body": "The main island and gateway, with deep harbours and easy access to the wider archipelago. Road Town serves as the natural hub for a multi-island programme."},
                {"label": "Nature", "title": "Virgin Gorda", "body": "Home to The Baths, a dramatic maze of granite boulders and hidden pools reached by short hikes and swims, one of the most photographed spots in the Caribbean."},
                {"label": "Leisure", "title": "Private Islands", "body": "Exclusive-use islands available for full-buyout group programmes, offering complete privacy for a welcome event, gala dinner, or multi-day retreat."},
                {"label": "Nature", "title": "Anegada", "body": "A low-lying coral atoll ringed by one of the world's largest barrier reefs, reachable by boat for a day of snorkeling and a famous lobster lunch."},
            ],
            "gastronomy": [
                {"label": "Culinary", "title": "Dockside Dining", "body": "Waterfront restaurants where the catch of the day arrives by boat, keeping menus fresh and service tied to the rhythm of the harbour."},
                {"label": "Culinary", "title": "Beach Bars", "body": "Laid-back spots built around rum, reggae, and ocean views. The BVI's famous 'Painkiller' cocktail originated in one of these beachfront bars."},
                {"label": "Culinary", "title": "Sunset Cruise Dinners", "body": "Dinner served underway as the boat cruises the coastline, combining a moving venue with uninterrupted water views through the meal."},
                {"label": "Culinary", "title": "Anegada Lobster Lunch", "body": "A signature grilled-lobster meal at a beach shack on Anegada, best paired with a full day on the reef beforehand."},
            ],
            "experiences": [
                {"label": "Adventure", "title": "Private Regatta", "body": "A friendly team sailing competition across a fleet of chartered boats, built around real teamwork and a prize-giving dinner to close the day."},
                {"label": "Adventure", "title": "Island Hopping", "body": "Visit multiple anchorages and beaches in a single day by boat, keeping the itinerary varied without ever repacking a bag."},
                {"label": "Adventure", "title": "Snorkeling the Wrecks", "body": "Guided dives and snorkels through the BVI's famous wreck sites, including the RMS Rhone, one of the Caribbean's best-preserved dive wrecks."},
                {"label": "Culture", "title": "Foxy's Beach Bar", "body": "A legendary Jost Van Dyke institution where live music and full-moon parties have drawn sailors for decades, a natural closing-night stop."},
            ],
        },
    },
    {
        "slug": "dominica",
        "name": "Dominica",
        "full_name": "Dominica",
        "headline": "Rainforest, rivers and room to breathe.",
        "intro": (
            "Dominica's mountain roads lead to waterfalls, thermal pools and deep green rainforest. Along the coast, the land drops to volcanic shores and clear marine reserves. It's a natural fit for small groups that want their days to revolve around being outdoors."
        ),
        "access": "International Direct Flight & Inter-Island Connection",
        "suited_to": "Wellness Retreats, Incentives & Private Groups",
        "gateway": {"label": "From USA", "value": "Direct 4h"},
        # Catalogue ("The Caribbean Edit"): island detail, what we can plan here, planning note.
        "detail": "UNESCO-listed Morne Trois Pitons National Park contains five live volcanoes and the famous Boiling Lake.",
        "plan": [
            ("Wellness retreats", "Plan slow mornings, forest walks with a local guide and a soak in warm mineral pools."),
            ("Incentives & private groups", "Set out for a waterfall outing, then gather for a lunch built around local produce."),
        ],
        "planning_note": "Offer a choice of activity levels and allow time for winding mountain roads.",
        "map": {"x": 620, "y": 345, "label": "right", "land": [(0, 0, 6, 12, 8)]},
        "panels": {
            "the-island": [
                "The Caribbean's wildest island: rainforest canopy, volcanic peaks, and rivers that outnumber the calendar days.",
                "Dominica is for groups who want their programme shaped by nature rather than a beach chair.",
            ],
            "gastronomy": [
                "Farm-to-table takes on new meaning here: much of what you eat was grown or caught within sight of the table.",
                "Outdoor dining beside rivers and waterfalls turns every meal into part of the adventure.",
            ],
            "experiences": [
                "Hike to hidden waterfalls, navigate rivers by kayak, or gather teams for conservation-minded challenges.",
                "This is the island for programmes built around discovery, energy, and genuine connection to place.",
            ],
        },
        "cards": {
            "the-island": [
                {"label": "Nature", "title": "Morne Trois Pitons", "body": "A UNESCO World Heritage rainforest park of volcanic peaks and crater lakes. Trails here range from an easy lookout walk to a full-day summit trek."},
                {"label": "Adventure", "title": "Boiling Lake", "body": "One of the world's largest fumaroles, reached by a guided hike through the aptly named Valley of Desolation, past bubbling sulphur springs and steam vents."},
                {"label": "Nature", "title": "Trafalgar Falls", "body": "Twin waterfalls just a short walk from the roadside, with pools at their base warm and cool respectively, fed by both a hot spring and a mountain river."},
                {"label": "Culture", "title": "Kalinago Territory", "body": "Home to the descendants of the region's original Carib inhabitants, where traditional crafts, canoe-building, and cassava farming are still practiced daily."},
            ],
            "gastronomy": [
                {"label": "Culinary", "title": "River-side Dining", "body": "Outdoor tables set beside rushing water, deep in the rainforest, turning even a working lunch into a genuinely immersive experience."},
                {"label": "Culinary", "title": "Farm-to-Table", "body": "Meals built around produce grown within sight of the kitchen, often harvested from the same estate hosting the dinner."},
                {"label": "Culinary", "title": "Local Bush Rum", "body": "A tasting of traditional herbal rum infusions unique to Dominica, each recipe passed down through generations and steeped with island roots and bark."},
                {"label": "Culinary", "title": "Sea Moss & Local Juices", "body": "A tasting of Dominica's traditional sea moss drinks and fresh tropical juices, a distinctive, healthful counterpoint to a rum-forward evening."},
            ],
            "experiences": [
                {"label": "Adventure", "title": "River Tubing", "body": "A guided float down one of the island's many freshwater rivers, easily scaled for groups of any size and fitness level."},
                {"label": "Adventure", "title": "Waterfall Hike", "body": "A team trek to a hidden falls, with a swim at the end, one of the most reliably crowd-pleasing half-day excursions on the island."},
                {"label": "Culture", "title": "Conservation Challenge", "body": "A team-building activity centered on local reforestation efforts, pairing hands-on planting with a briefing from island conservation guides."},
                {"label": "Wellness", "title": "Hot Sulphur Springs", "body": "Natural volcanic pools warmed from below the earth, a restorative close to a day of hiking and an easy way to slow a programme's pace."},
            ],
        },
    },
    {
        "slug": "grenada",
        "name": "Grenada",
        "full_name": "Grenada",
        "headline": "Follow the scent of spice and cacao.",
        "intro": (
            "Grand Anse is all soft sand and wide-open sea. Inland, nutmeg trees, cacao estates and waterfalls tell a different story. Grenada makes it easy to build an intimate programme that brings chefs, growers and local makers to the table."
        ),
        "access": "International Direct Flight & Inter-Island Connection",
        "suited_to": "Incentives & Retreats, Weddings & Celebrations",
        "gateway": {"label": "From USA", "value": "Direct 4h"},
        # Catalogue ("The Caribbean Edit"): island detail, what we can plan here, planning note.
        "detail": "Grenada's national flag features a nutmeg, a nod to the island's spice-growing heritage.",
        "plan": [
            ("Incentives & retreats", "Visit a cacao estate for a tasting, then return to the coast for a private dinner inspired by island spices."),
            ("Weddings & celebrations", "Pair a garden ceremony or beachfront reception with a local chocolate gift for each guest."),
        ],
        "planning_note": "Allow extra travel time when pairing a coastal venue with inland farms or waterfalls.",
        "map": {"x": 590, "y": 490, "label": "right", "land": [(0, 0, 5.5, 9, 20)]},
        "panels": {
            "the-island": [
                "Known as the Spice Isle, Grenada layers lush landscape with genuine cultural depth.",
                "Historic estates and tropical gardens give programmes here a sense of place few islands can match.",
            ],
            "gastronomy": [
                "Nutmeg, cocoa, and spice run through everything, from market stalls to fine dining tables.",
                "A culinary programme here doubles as a cultural one; the flavours carry the island's story.",
            ],
            "experiences": [
                "Sail the coastline, hike to hidden waterfalls, or gather for a beachfront gala beneath the palms.",
                "Grenada suits groups who want their programme to feel rooted in something real.",
            ],
        },
        "cards": {
            "the-island": [
                {"label": "Nature", "title": "Grand Anse Beach", "body": "Two miles of soft white sand, framed by resorts and reef, regularly ranked among the finest beaches in the Caribbean and an easy anchor for a full-day programme."},
                {"label": "Culture", "title": "Historic Estates", "body": "Restored plantation houses set among tropical gardens, many still operating as working spice or cocoa farms open for private group tours and dinners."},
                {"label": "Culture", "title": "St. George's", "body": "A colourful harbour town of colonial architecture and hillside views, its horseshoe-shaped Carenage harbour one of the most photogenic in the region."},
                {"label": "Nature", "title": "Grand Etang Rainforest", "body": "A volcanic crater lake at the island's green heart, ringed by rainforest trails and lookout points over both coasts."},
            ],
            "gastronomy": [
                {"label": "Culinary", "title": "Spice Market Tour", "body": "A guided walk through stalls of nutmeg, cocoa, and local produce, led by vendors who can trace each spice back to the estate it was grown on."},
                {"label": "Culinary", "title": "Estate Dinners", "body": "Multi-course meals served on the grounds of a historic plantation, pairing colonial-era architecture with contemporary Grenadian cooking."},
                {"label": "Culinary", "title": "Chocolate Tasting", "body": "A tasting flight from the island's own cocoa-to-bar producers, walking guests from raw bean through fermentation to the finished bar."},
                {"label": "Culinary", "title": "Nutmeg Rum Cocktails", "body": "Signature cocktails built around the island's namesake spice, mixed by local bartenders who use nutmeg the way other islands use lime."},
            ],
            "experiences": [
                {"label": "Adventure", "title": "Waterfall Sailing Day", "body": "A coastal sail combined with a hike to a hidden waterfall, pairing time on the water with a cooling swim inland."},
                {"label": "Adventure", "title": "Underwater Sculpture Park", "body": "A snorkel tour of the world's first underwater sculpture garden, its submerged figures now colonized by coral and reef fish."},
                {"label": "Culture", "title": "Beachfront Gala", "body": "An elegant closing dinner staged beneath the palms at the shoreline, with the sound of the surf as a natural backdrop to speeches and toasts."},
                {"label": "Culture", "title": "River Antoine Rum Distillery", "body": "The Caribbean's oldest functioning water-wheel rum distillery, still producing overproof rum by hand for a hands-on tasting tour."},
            ],
        },
    },
    {
        "slug": "barbados",
        "name": "Barbados",
        "full_name": "Barbados",
        "headline": "West-coast ease, Atlantic drama.",
        "intro": (
            "Barbados moves from gentle west-coast water to Bathsheba's dramatic Atlantic surf. In between are rum houses, historic Bridgetown and a food culture that can take a group from an elegant private dinner to a lively fish fry."
        ),
        "access": "International Direct Flight & Inter-Island Connection",
        "suited_to": "Meetings & Incentives, Weddings & Social Events",
        "gateway": {"label": "From USA", "value": "Direct 4h"},
        # Catalogue ("The Caribbean Edit"): island detail, what we can plan here, planning note.
        "detail": "Mount Gay's oldest surviving property deed is dated 1703.",
        "plan": [
            ("Meetings & incentives", "Pair a resort meeting with a guided rum tasting or a chef-led Bajan dinner."),
            ("Weddings & social events", "Build a weekend around a west-coast ceremony, a catamaran outing and a relaxed farewell brunch."),
        ],
        "planning_note": "Choose the event base by the rhythm of the programme and plan a dedicated east-coast outing.",
        "map": {"x": 770, "y": 445, "label": "right", "land": [(0, 0, 6.5, 9, -15)]},
        "panels": {
            "the-island": [
                "Polished infrastructure meets genuine island culture: Barbados is built to handle scale without losing character.",
                "It's the island of choice when a programme needs both sophistication and capacity.",
            ],
            "gastronomy": [
                "Rum runs through everything here, poured with the same pride in a roadside shack as a candlelit dining room.",
                "A single evening can move your group from sun-warmed street food to a chef's tasting menu, and feel completely natural either way.",
            ],
            "experiences": [
                "Sail the calm turquoise of the west coast, wander centuries-old plantation estates, or gather for a gala with your toes nearly in the sand.",
                "Barbados has the scale and polish for your most ambitious programme, without ever losing that personal, looked-after feeling.",
            ],
        },
        "cards": {
            "the-island": [
                {"label": "Leisure", "title": "Platinum Coast", "body": "The island's premier stretch of luxury resorts and calm west-coast water, home to some of the Caribbean's most established five-star properties."},
                {"label": "Culture", "title": "Bridgetown", "body": "A UNESCO-listed capital blending colonial history with modern energy, its historic Garrison district and harbour front well suited to a walking tour."},
                {"label": "Culture", "title": "Plantation Estates", "body": "Historic great houses set among sugar cane fields and gardens, several restored and open for private group tours and estate dinners."},
                {"label": "Nature", "title": "East Coast & Bathsheba", "body": "A dramatically different Barbados on the Atlantic side, with rugged cliffs, surf breaks, and a wilder coastline than the calm west."},
            ],
            "gastronomy": [
                {"label": "Culinary", "title": "Oistins Fish Fry", "body": "A lively, casual seafood market that turns into a nightly street party, with grilled mahi-mahi, flying fish, and live music drawing locals and visitors alike."},
                {"label": "Culinary", "title": "Rum Heritage Tour", "body": "A tasting tour through the birthplace of Caribbean rum, visiting the island's historic distilleries where the spirit was first commercially produced."},
                {"label": "Culinary", "title": "Fine Dining Rooms", "body": "White-tablecloth restaurants pairing local ingredients with global technique, many set directly on the Platinum Coast waterfront."},
                {"label": "Culinary", "title": "Flying Fish & Cou-Cou", "body": "Barbados's national dish, served everywhere from roadside stalls to formal dining rooms, a signature tasting stop for any culinary-themed programme."},
            ],
            "experiences": [
                {"label": "Adventure", "title": "Catamaran & Turtles", "body": "A sail along the west coast with a stop to swim alongside sea turtles in clear, calm water, one of the island's most requested group excursions."},
                {"label": "Culture", "title": "Plantation Tour", "body": "A guided visit through one of the island's working sugar estates, tracing the crop's history from field to distillery."},
                {"label": "Culture", "title": "Beachfront Gala", "body": "A polished evening event on one of the island's signature beaches, scaled easily from an intimate dinner to a large-group conference close."},
                {"label": "Adventure", "title": "Surf Lessons at Bathsheba", "body": "Group surf lessons on the island's Atlantic coast, a high-energy team activity for programmes that want to move beyond the calm west-coast water."},
            ],
        },
    },
    {
        "slug": "guadeloupe",
        "name": "Guadeloupe",
        "full_name": "Guadeloupe",
        "headline": "From mangrove channels to mountain trails.",
        "intro": (
            "Grande-Terre's beaches and Basse-Terre's rainforest are close enough to combine but feel worlds apart. Add market mornings, Creole cooking and the mangroves of the Grand Cul-de-Sac Marin for a programme with a different pace each day."
        ),
        "access": "International Direct Flights & Inter-Island Connection",
        "suited_to": "Meetings & Incentives, Retreats & Celebrations",
        "gateway": {"label": "From Europe", "value": "Direct from Paris"},
        # Catalogue ("The Caribbean Edit"): island detail, what we can plan here, planning note.
        "detail": "Basse-Terre and Grande-Terre form Guadeloupe's familiar butterfly shape, with the Rivière Salée between them.",
        "plan": [
            ("Meetings & incentives", "Take your team onto the water for our speedboat treasure hunt, then bring everyone together for a Creole dinner."),
            ("Retreats & celebrations", "Plan a rainforest morning followed by a long lunch or a private dinner with a local chef."),
        ],
        "planning_note": "Build the schedule around tides and sea conditions for boat activities, especially if combining land and water.",
        "map": {"x": 622, "y": 275, "label": "right", "land": [(-6, 0, 6, 8, 10), (5, 1, 7, 5, -20)]},
        "panels": {
            "the-island": [
                "Two islands joined at the waist: Grande-Terre's limestone plains and white beaches on one wing, Basse-Terre's volcanic peaks and rainforest on the other.",
                "Guadeloupe gives a programme range without long transfers, from a beach morning to a waterfall walk in the same day.",
            ],
            "gastronomy": [
                "Creole cooking is the island's heartbeat: colombo, accras and fresh fish, served in beach shacks and family kitchens alike.",
                "Market mornings, rhum agricole and a private dinner with a local chef turn every meal into part of the story.",
            ],
            "experiences": [
                "Speedboats across the lagoon, kayaks through the mangroves and trails into the national park keep each day moving.",
                "Guadeloupe suits groups who want a different pace every day, and a Creole table to come back to every night.",
            ],
        },
        "cards": {
            "the-island": [
                {"label": "Nature", "title": "Basse-Terre Rainforest", "body": "The western wing is a national park of rainforest, rivers and waterfalls, crowned by La Soufrière volcano. Guided walks range from short forest loops to a full summit hike."},
                {"label": "Leisure", "title": "Grande-Terre Beaches", "body": "Sainte-Anne and Saint-François line the eastern wing with calm, reef-sheltered water and long white beaches, an easy base for a group stay."},
                {"label": "Nature", "title": "Pointe des Châteaux", "body": "A limestone headland at the island's eastern tip, where the Atlantic meets the Caribbean Sea. A walk to the cross at the top rewards the group with sweeping views."},
                {"label": "Culture", "title": "Deshaies", "body": "A colourful fishing village on Basse-Terre's north-west coast, with a waterfront of small restaurants and a botanical garden in the hills above the bay."},
            ],
            "gastronomy": [
                {"label": "Culinary", "title": "Market Mornings", "body": "Spice stalls, tropical fruit and island vanilla at the covered markets of Pointe-à-Pitre, best visited early with a local guide."},
                {"label": "Culinary", "title": "Creole Cooking", "body": "A hands-on session with a local cook: colombo curry, accras and a court-bouillon of the day's catch, eaten together at the end."},
                {"label": "Culinary", "title": "Rhum Agricole", "body": "Guadeloupe distils its rum from fresh sugar-cane juice. A guided distillery visit pairs the story of the cane with a tasting of aged and white rhums."},
                {"label": "Culinary", "title": "Private Chef Dinner", "body": "A dinner built around local produce and fish, hosted by a Guadeloupean chef in a villa or a beachfront setting."},
            ],
            "experiences": [
                {"label": "Adventure", "title": "Speedboat Treasure Hunt", "body": "Our signature team outing: captains, riddles and a trail of clues along the coast, with one final find to bring the teams back together."},
                {"label": "Nature", "title": "Grand Cul-de-Sac Marin", "body": "A protected lagoon of mangrove channels, sandbanks and islets, explored by boat or kayak with a naturalist guide."},
                {"label": "Adventure", "title": "Cousteau Reserve", "body": "Snorkelling and diving around the Pigeon Islands off Basse-Terre's west coast, a marine reserve known for its coral and clear water."},
                {"label": "Nature", "title": "Waterfall Walk", "body": "A guided rainforest trail to the Carbet Falls, among the highest in the Lesser Antilles, at a pace set by the group."},
            ],
        },
    },
    {
        "slug": "martinique",
        "name": "Martinique",
        "full_name": "Martinique",
        "headline": "Creole tables and volcanic horizons.",
        "intro": (
            "Northern Martinique brings forested slopes, black-sand shores and the silhouette of Mount Pelée. Head south and fishing villages open onto sheltered bays. Between them, distilleries, markets and Creole kitchens give the island its own flavour."
        ),
        "access": "International Direct Flights & Inter-Island Connection",
        "suited_to": "Incentives & Retreats, Weddings & Celebrations",
        "gateway": {"label": "From Europe", "value": "Direct from Paris"},
        # Catalogue ("The Caribbean Edit"): island detail, what we can plan here, planning note.
        "detail": "The volcanoes and forests of Mount Pelée and the northern pitons joined UNESCO's World Heritage List in 2023.",
        "plan": [
            ("Incentives & retreats", "Plan a rhum agricole tasting, a Creole cooking session or a guided walk in the volcanic north."),
            ("Weddings & celebrations", "Host an estate dinner or build a beachside wedding weekend around the island's south coast."),
        ],
        "planning_note": "Pick a base around the anchor event and group northern and southern outings on separate days.",
        "map": {"x": 648, "y": 402, "label": "right", "land": [(0, 0, 6, 11, -25)]},
        "panels": {
            "the-island": [
                "Two islands in one: a green, volcanic north under Mount Pelée and a sunlit south of sheltered bays and fishing villages.",
                "Martinique gives a programme both drama and ease, with historic estates and Creole culture running through it all.",
            ],
            "gastronomy": [
                "Rhum agricole, Creole kitchens and lively markets give Martinique a flavour all its own.",
                "An estate dinner among the cane fields can be as memorable as anything else on the programme.",
            ],
            "experiences": [
                "Walk the volcanic north, sail the southern bays or stand in the shallows of the white sandbanks offshore.",
                "Martinique suits groups who want culture and landscape in equal measure.",
            ],
        },
        "cards": {
            "the-island": [
                {"label": "Nature", "title": "Mount Pelée", "body": "The volcano that shapes the north, its forested slopes and pitons now a UNESCO World Heritage site. Guided walks lead to lookouts over both coasts."},
                {"label": "Culture", "title": "Saint-Pierre", "body": "The island's former capital, destroyed by Mount Pelée's eruption in 1902. Its ruins and small museum tell one of the Caribbean's most striking stories."},
                {"label": "Leisure", "title": "Les Salines", "body": "A long crescent of pale sand and palms on the southern tip, one of the island's best-loved beaches and an easy setting for a beach day."},
                {"label": "Culture", "title": "Fort-de-France", "body": "The capital's waterfront, covered market and colonial architecture make a lively half-day walk with a local guide."},
            ],
            "gastronomy": [
                {"label": "Culinary", "title": "Rhum Agricole Tasting", "body": "Martinique's rum is made from fresh cane juice and carries its own AOC. A distillery tasting walks the group from the cane field to the aged rhums."},
                {"label": "Culinary", "title": "Creole Cooking", "body": "Accras, blaff and colombo prepared with a local cook, who shares the island's spices and the stories behind each dish."},
                {"label": "Culinary", "title": "Estate Dinner", "body": "A private dinner on the grounds of a historic habitation, with long tables set among gardens and old stone buildings."},
                {"label": "Culinary", "title": "Grand Marché", "body": "Fort-de-France's covered market, full of spices, flowers and tropical fruit, best visited in the morning before a cooking session."},
            ],
            "experiences": [
                {"label": "Adventure", "title": "Volcanic North Walk", "body": "A guided walk through rainforest and river gorges in the north, with a choice of routes to suit the group's pace."},
                {"label": "Leisure", "title": "Les Fonds Blancs", "body": "Shallow white sandbanks off the east coast where guests can stand waist-deep in turquoise water, reached by boat for a relaxed afternoon."},
                {"label": "Adventure", "title": "Southern Bay Sail", "body": "A catamaran day along the south coast, past Diamond Rock and into sheltered bays for swimming and lunch on board."},
                {"label": "Culture", "title": "Habitation Visit", "body": "A guided visit to a historic sugar estate, combining gardens, architecture and the island's rum heritage."},
            ],
        },
    },
]

# Catalogue order (destination index, "Nine places to begin").
ORDER = ["saint-martin", "st-barth", "anguilla", "dominica", "british-virgin-islands",
         "barbados", "grenada", "guadeloupe", "martinique"]
ISLANDS.sort(key=lambda isle: ORDER.index(isle["slug"]))

ISLAND_BY_SLUG = {isle["slug"]: isle for isle in ISLANDS}


def get_island(slug):
    return ISLAND_BY_SLUG.get(slug)


def next_island(slug):
    """Return the next island in ISLANDS order, wrapping at the end."""
    idx = next((i for i, isle in enumerate(ISLANDS) if isle["slug"] == slug), 0)
    return ISLANDS[(idx + 1) % len(ISLANDS)]


# ---------------------------------------------------------------------------
# Per-island connection data (for the map cards)
# ---------------------------------------------------------------------------
CONNECTIONS = {
    "anguilla": [("Ferry", "25-30 min", "frequent daily crossings"), ("Flight", "10 min", "private / charter")],
    "st-barth": [("Ferry", "45–60 min", "scheduled daily"), ("Flight", "10 min", "scheduled, several carriers")],
    "british-virgin-islands": [("Ferry", "~2 hrs", "via connection"), ("Flight", "30–40 min", "charter recommended")],
    "barbados": [("Flight", "~2.5–3 hrs", "via San Juan / Antigua")],
    "dominica": [("Flight", "~2–2.5 hrs", "via Antigua / San Juan")],
    "grenada": [("Flight", "~2.5–3 hrs", "via San Juan / Antigua")],
    "guadeloupe": [("Flight", "~1 hr", "from Saint Martin, scheduled"), ("Ferry", "~3.5 hrs", "to Martinique, via Dominica")],
    "martinique": [("Flight", "~40 min", "from Guadeloupe, scheduled"), ("Ferry", "~3.5 hrs", "from Guadeloupe, via Dominica")],
}

# ---------------------------------------------------------------------------
# Access table — GETTING_THERE (assistant knowledge only; no longer rendered).
# ---------------------------------------------------------------------------
GETTING_THERE = [
    ("Saint Martin / Sint Maarten", "Direct flight", "saint-martin"),
    ("Anguilla", "Fly or boat via SXM", "anguilla"),
    ("St Barths", "Fly or boat via SXM", "st-barth"),
    ("Guadeloupe", "Direct flight", "guadeloupe"),
    ("Martinique", "Direct flight", "martinique"),
    ("Dominica", "Via regional connection", "dominica"),
    ("Grenada", "Direct flight", "grenada"),
    ("Barbados", "Direct flight", "barbados"),
]

ORIGINS = ["Toronto", "New York", "Miami", "Panama City"]

# Islands served but without a destination page, drawn on the regional map as
# plain labelled dots. Empty: every island The DMC Caribbean serves has a page.
# "land" on every map entry: stylised landmass ellipses (dx, dy, rx, ry, rotation°)
# relative to the island's map point — drawn with an organic coastline filter.
MAP_EXTRA_ISLANDS = []

# Gateway cities and the island each dashed route runs to (map coords).
MAP_GATEWAYS = [
    {"name": "Toronto", "x": 96, "y": 58, "to": (455, 190)},
    {"name": "Miami", "x": 78, "y": 250, "to": (455, 190)},
    {"name": "New York", "x": 96, "y": 352, "to": (622, 275)},
    {"name": "Panama City", "x": 118, "y": 498, "to": (590, 490)},
]

# Approximate flight times (hours, planning estimates only) per origin, keyed by
# island name as it appears in GETTING_THERE. Used to populate the accordion detail.
APPROX_TIMES = {
    "Saint Martin / Sint Maarten": {"Toronto": "4h 45m", "New York": "4h 00m", "Miami": "3h 00m", "Panama City": "3h 00m"},
    "Anguilla": {"Toronto": "—", "New York": "4h 15m", "Miami": "3h 00m", "Panama City": "—"},
    "St Barths": {"Toronto": "—", "New York": "—", "Miami": "—", "Panama City": "—"},
    "Guadeloupe": {"Toronto": "—", "New York": "—", "Miami": "—", "Panama City": "—"},
    "Martinique": {"Toronto": "—", "New York": "—", "Miami": "—", "Panama City": "—"},
    "Dominica": {"Toronto": "—", "New York": "4h 45m", "Miami": "3h 30m", "Panama City": "—"},
    "Grenada": {"Toronto": "5h 20m", "New York": "5h 00m", "Miami": "3h 45m", "Panama City": "—"},
    "Barbados": {"Toronto": "5h 15m", "New York": "5h 00m", "Miami": "3h 45m", "Panama City": "3h 30m"},
}

# ---------------------------------------------------------------------------
# AIRLIFT — direct, nonstop scheduled flights only (client-supplied, Sept 2026).
#
# Drives the "Getting to Your Island" accordion (MODULE 2b): one dropdown per
# island, closed label "Direct Flights", open list of departure city + nonstop
# time, and the route diagram beside it. Connecting flights and boat transfers
# are deliberately absent from this section.
#
# routes: (departure city, nonstop time, seasonal) — seasonal renders "Seasonal*".
# boat:   (from island, crossing time) — the one sea transfer the client asks to
#         show here, for the two islands reached by boat from Saint Martin.
# note:   a line shown under the routes (St Barths has no long-haul service).
# ---------------------------------------------------------------------------
DIRECT_FLIGHTS = [
    {
        "name": "Saint Martin / Sint Maarten", "slug": "saint-martin", "code": "SXM",
        "routes": [
            ("Miami", "3h", False),
            ("New York / Newark", "4h", False),
            ("Atlanta", "3h 45", False),
            ("Charlotte", "3h 45", False),
            ("Orlando", "3h", False),
            ("Fort Lauderdale", "3h", False),
            ("Boston", "4h 15", False),
            ("Baltimore", "4h", False),
            ("Philadelphia", "4h", False),
            ("Washington", "4h", False),
            ("Chicago", "4h 45", False),
            ("Minneapolis", "5h", False),
            ("Toronto", "4h 45", False),
            ("Montreal", "4h 40", False),
            ("Panama City", "3h", False),
            ("Santo Domingo", "1h 20", False),
        ],
    },
    {
        "name": "Anguilla", "slug": "anguilla", "code": "AXA",
        "boat": ("Saint Martin", "25-30 min"),
        "routes": [
            ("Miami", "3h", False),
            ("Newark", "4h 15", False),
            ("Baltimore", "4h", False),
            ("Boston", "4h 30", False),
            ("Santo Domingo", "1h 30", False),
        ],
    },
    {
        "name": "St Barths", "slug": "st-barth", "code": "SBH",
        "boat": ("Saint Martin", "45-60 min"),
        "routes": [
            ("San Juan", "1h 5", False),
        ],
        "note": ("No direct scheduled flights are currently available from mainland USA, "
                 "Canada or Latin America."),
    },
    {
        "name": "British Virgin Islands · Tortola", "slug": "british-virgin-islands", "code": "EIS",
        "routes": [
            ("Miami", "3h", False),
            ("Santo Domingo", "1h 15", False),
        ],
    },
    {
        "name": "Grenada", "slug": "grenada", "code": "GND",
        "routes": [
            ("Miami", "3h 45", False),
            ("New York", "5h", False),
            ("Atlanta", "4h 30", False),
            ("Charlotte", "4h 30", False),
            ("Toronto", "5h 20", False),
            ("Georgetown, Guyana", "1h 30", False),
        ],
    },
    {
        "name": "Dominica", "slug": "dominica", "code": "DOM",
        "routes": [
            ("Miami", "3h 30", False),
            ("Newark", "4h 45", False),
        ],
    },
    {
        "name": "Barbados", "slug": "barbados", "code": "BGI",
        "routes": [
            ("Miami", "3h 45", False),
            ("New York / Newark", "5h", False),
            ("Atlanta", "4h 30", False),
            ("Charlotte", "4h 30", False),
            ("Boston", "5h 15", False),
            ("Philadelphia", "5h", False),
            ("Washington", "4h 45", False),
            ("Toronto", "5h 15", False),
            ("Montreal", "5h 30", False),
            ("Halifax", "5h", False),
            ("Panama City", "3h 30", False),
            ("Georgetown, Guyana", "1h 30", False),
        ],
    },
]

def _minutes(text):
    """'4h 45' / '3h' / '1h 20' -> minutes, for picking the shortest route."""
    hours, _, rest = text.partition("h")
    return int(hours.strip()) * 60 + (int(rest.strip()) if rest.strip() else 0)


# Short regional hops make poor headline routes for a North American buyer.
REGIONAL_GATEWAYS = {"Santo Domingo", "San Juan", "Georgetown, Guyana"}


def _direct_chip(island):
    """One 'DIRECT' chip for the regional map card, built from the flight table.

    Headlines the shortest long-haul gateway, falling back to a regional one
    when that is all the island has (St Barths)."""
    routes = island["routes"]
    longhaul = [r for r in routes if r[0] not in REGIONAL_GATEWAYS] or routes
    city, time, _ = min(longhaul, key=lambda r: _minutes(r[1]))
    note = f"nonstop from {city}" if len(routes) == 1 else f"{len(routes)} nonstop gateways, from {city}"
    return ("Direct", time, note)


# Every island with direct service leads its map card with that fact; the
# ferry / charter chips below it stay as the ways in from Saint Martin.
for _island in DIRECT_FLIGHTS:
    CONNECTIONS.setdefault(_island["slug"], [])
    CONNECTIONS[_island["slug"]] = [_direct_chip(_island)] + [
        chip for chip in CONNECTIONS[_island["slug"]] if chip[0] != "Direct"
    ]


AIRLIFT_LABEL = "Direct Flights"
AIRLIFT_SEASONAL_NOTE = "Seasonal*"

GETTING_THERE_DISCLAIMER = (
    "Flight times are approximate. Routes, frequencies and availability may vary "
    "according to season and airline schedules."
)



# ---------------------------------------------------------------------------
# TRAVEL MAP (revision brief, Dec 2026): one interactive map on Connected and
# the homepage. Per island: its airport code (for the "Check current schedules"
# link), and the onward legs beyond direct flights. Each leg is
# (mode, from, time, note, from_slug): mode is "connecting" or "ferry";
# from_slug draws a line on the map when the leg starts at another of our
# islands, None when it starts off the map (Antigua, San Juan).
# Direct flights come from DIRECT_FLIGHTS above. Every route and time here is a
# planning guide carried over from the previous site: verify before launch.
# ---------------------------------------------------------------------------
AIRPORT_CODES = {
    "saint-martin": "SXM", "st-barth": "SBH", "anguilla": "AXA", "dominica": "DOM",
    "british-virgin-islands": "EIS", "barbados": "BGI", "grenada": "GND",
    "guadeloupe": "PTP", "martinique": "FDF",
}

ONWARD = {
    "saint-martin": [],
    "st-barth": [
        ("ferry", "Saint Martin", "45–60 min", "scheduled daily", "saint-martin"),
        ("connecting", "Saint Martin", "10 min", "scheduled, several carriers", "saint-martin"),
    ],
    "anguilla": [
        ("ferry", "Saint Martin", "25–30 min", "frequent daily crossings", "saint-martin"),
        ("connecting", "Saint Martin", "10 min", "private or charter", "saint-martin"),
    ],
    "dominica": [
        ("connecting", "Antigua or San Juan", "~2–2.5 hrs", "connecting flight", None),
    ],
    "british-virgin-islands": [
        ("connecting", "Saint Martin", "30–40 min", "charter recommended", "saint-martin"),
        ("ferry", "Saint Martin", "~2 hrs", "with a connection", "saint-martin"),
    ],
    "barbados": [
        ("connecting", "San Juan or Antigua", "~2.5–3 hrs", "connecting flight", None),
    ],
    "grenada": [
        ("connecting", "San Juan or Antigua", "~2.5–3 hrs", "connecting flight", None),
    ],
    "guadeloupe": [
        ("connecting", "Saint Martin", "~1 hr", "scheduled", "saint-martin"),
        ("ferry", "Martinique", "~3.5 hrs", "via Dominica", "martinique"),
    ],
    "martinique": [
        ("connecting", "Guadeloupe", "~40 min", "scheduled", "guadeloupe"),
        ("ferry", "Guadeloupe", "~3.5 hrs", "via Dominica", "guadeloupe"),
    ],
}

TRAVEL_MODES = {
    "direct": "Direct flights",
    "connecting": "Connecting flights",
    "ferry": "Ferry or boat",
}


def travel_for(island):
    """Everything the travel map shows for one island, as plain data."""
    slug = island["slug"]
    flights = next((f for f in DIRECT_FLIGHTS if f["slug"] == slug), None)
    direct = [{"city": c, "time": t, "seasonal": bool(s)} for c, t, s in (flights or {}).get("routes", [])]
    return {
        "direct": direct,
        "direct_note": (flights or {}).get("note") or ("" if direct else f"{island['gateway']['value']} ({island['gateway']['label'].replace('From ', '')})"),
        "onward": [{"mode": m, "from": f, "time": t, "note": n, "from_slug": fs} for m, f, t, n, fs in ONWARD.get(slug, [])],
        "code": AIRPORT_CODES.get(slug, ""),
    }
