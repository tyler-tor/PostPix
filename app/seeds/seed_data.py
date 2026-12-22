"""PostPix demo data: who the users are, what they post, and who comments,
likes and follows.

Images: every post points at an entry in media_manifest.json ("posts" -> "1".."50").
Thirty are free CC0 photos from Wikimedia Commons (originally on Unsplash),
credited in PHOTO_CREDITS.md. Twenty are original illustrations drawn with
code, posted by the two illustrator accounts (nora.inks and sam.sketches).
Profile pictures are original initials artwork.

Captions are unique on purpose: `flask demo reset` finds the demo user's
posts by caption.
"""
import random

DEMO = 1

# n: (username, email, first name, last name)
USERS = {
    1: ('Demo', 'demo@aa.io', 'Demo', 'User'),
    2: ('maya.trails', 'maya@example.com', 'Maya', 'Okafor'),
    3: ('jonah.snow', 'jonah@example.com', 'Jonah', 'Lindqvist'),
    4: ('priya.eats', 'priya@example.com', 'Priya', 'Raman'),
    5: ('leo.wanders', 'leo@example.com', 'Leo', 'Martins'),
    6: ('tessa.coast', 'tessa@example.com', 'Tessa', 'Kahale'),
    7: ('wild.ezra', 'ezra@example.com', 'Ezra', 'Whitfield'),
    8: ('nora.inks', 'nora@example.com', 'Nora', 'Castellanos'),
    9: ('sam.sketches', 'sam@example.com', 'Sam', 'Adeyemi'),
    10: ('hana.fields', 'hana@example.com', 'Hana', 'Sato'),
    11: ('coloradocal', 'cal@example.com', 'Cal', 'Brennan'),
    12: ('rosie.bakes', 'rosie@example.com', 'Rosie', 'Albright'),
    13: ('mateo.night', 'mateo@example.com', 'Mateo', 'Ruiz'),
    14: ('june.family', 'june@example.com', 'June', 'Park'),
    15: ('felix.fog', 'felix@example.com', 'Felix', 'Novak'),
}

# Post n uses image n of the manifest. (user n, caption)
POSTS = {
    1: (8, 'Sunrise hike, in shapes. Trying a warmer palette this month.'),
    2: (2, 'Suspension bridge, deep forest, zero cell signal. Perfect Saturday.'),
    3: (6, 'The Twelve Apostles at golden hour. Photos don\'t do the scale justice.'),
    4: (DEMO, 'Fourth of July sunset on the Maine coast, right before the fireworks.'),
    5: (9, 'Rainy night downtown. She needed a red umbrella.'),
    6: (3, 'Fresh snow overnight. The whole ridge went quiet.'),
    7: (4, 'First strawberries of the season. They did not make it home.'),
    8: (11, 'Clear night outside Nathrop. You can actually see the stars out here.'),
    9: (8, 'Campfire under the Milky Way, drawn from a trip I keep thinking about.'),
    10: (15, 'Half frozen, half moving. Stood here way too long.'),
    11: (5, 'A day in London: markets, rain, repeat.'),
    12: (14, 'His first real ride at the fair. Dad screamed louder.'),
    13: (9, 'Kayak, lake, mountains. Practicing reflections.'),
    14: (10, 'Rush hour in Montepulciano.'),
    15: (7, 'Two arctic foxes in central Iceland, one of each color.'),
    16: (DEMO, 'That color is real. Glacier water and a whole lot of sun.'),
    17: (8, 'Balloon festival morning. Stripes everywhere.'),
    18: (12, 'Two loaves from a little bakery in Prague. One was gone before the tram came.'),
    19: (6, 'Climbed out to the farthest rock. Worth the wet shoes.'),
    20: (9, 'Golden hour bike ride. Long shadows, empty road.'),
    21: (3, 'Cold weekend in the mountains. The lake was glass at 7am.'),
    22: (15, 'The city disappearing into the fog. My favorite kind of morning.'),
    23: (9, 'Lighthouse at dusk. The beam took five tries.'),
    24: (2, 'Morning miles on the old logging road. Smells like pine and rain.'),
    25: (8, 'Snowy cabin, chimney going, moon out. A cozy one for a friend.'),
    26: (10, 'Lost him in the flower field for a minute. Found him by the giggles.'),
    27: (5, 'The friendship alleys of Yazd. Every turn looks like a painting.'),
    28: (9, 'Desert road trip, sketch three of the series.'),
    29: (7, 'Elk moving through in the snow. Kept my distance and a long lens.'),
    30: (DEMO, 'Last chair of the day. Legs done, worth it.'),
    31: (8, 'Cherry blossom walk. Spring can\'t come soon enough.'),
    32: (13, 'Finale. Every year I say I\'ll get the shot, and this year I did.'),
    33: (4, 'The vines are heavy this year. Harvest is close.'),
    34: (8, 'Northern lights over the lake. Someday I\'ll see them for real.'),
    35: (6, 'Sydney beach day. Water this blue should be illegal.'),
    36: (9, 'Catching the big one. Surf series, part one.'),
    37: (14, 'She named the chick Pancake. We are not keeping the chick.'),
    38: (15, 'Freezing morning walk. Minus twelve and the sun barely up.'),
    39: (8, 'Autumn walk with the dog. Every leaf a different orange.'),
    40: (11, 'Campfire, two chairs, no plans. Best kind of night.'),
    41: (9, 'Kite day and a picnic. Simple shapes, happy colors.'),
    42: (12, 'Three years old means a three-layer cake. Those are the rules.'),
    43: (8, 'Misty morning on the lake. Quiet colors only.'),
    44: (5, 'Sunrise down 53rd Street. New York is very pretty at 6am.'),
    45: (9, 'City lights and the bridge. Night palette practice.'),
    46: (15, 'Fog, frost, and one little house holding its ground.'),
    47: (9, 'First tracks. Ski season is officially open.'),
    48: (8, 'Terraced hills and a little red roof.'),
    49: (9, 'Waterfall hike. The mist was the fun part to draw.'),
    50: (8, 'Beach sunset study. Palm trees are harder than people.'),
}

# (user n, post n, text)
COMMENTS = [
    (2, 1, 'This is exactly what the trail looked like last weekend.'),
    (9, 1, 'That glow behind the ridge is so good.'),
    (DEMO, 1, 'Would buy this as a print.'),
    (11, 2, 'Is that the bridge past the second trailhead?'),
    (2, 2, 'Yep! Go early, it gets busy after 10.'),
    (5, 3, 'On my list. How long was the drive from Melbourne?'),
    (6, 3, 'About three hours along the coast road. Stop everywhere.'),
    (6, 4, 'Maine sunsets hit different.'),
    (14, 4, 'Gorgeous. Did you stay for the fireworks?'),
    (DEMO, 4, 'We did! Watched them from the rocks.'),
    (13, 5, 'The rain streaks are perfect.'),
    (12, 7, 'Strawberry shortcake season!'),
    (4, 7, 'Already planning it.'),
    (13, 8, 'Need to get out there with my camera.'),
    (11, 8, 'New moon next week, you should.'),
    (15, 10, 'I could stand here for hours too.'),
    (10, 12, 'His face! Love this.'),
    (2, 13, 'Makes me want to get the kayak out.'),
    (10, 14, 'They had right of way, obviously.'),
    (DEMO, 14, 'Traffic I would happily sit in.'),
    (7, 15, 'Patient for two hours, worth every minute.'),
    (3, 15, 'Unreal. The white one is so fluffy.'),
    (2, 16, 'Where is this? Adding it to the list.'),
    (DEMO, 16, 'Canadian Rockies. Go in late summer.'),
    (6, 16, 'That blue!'),
    (4, 18, 'Need the name of that bakery.'),
    (12, 18, 'Small place near the old town square, no sign. Follow the smell.'),
    (2, 19, 'Brave. Those rocks look slippery.'),
    (8, 20, 'Love the road lines. Very clean.'),
    (3, 21, 'Still dreaming about this lake.'),
    (5, 22, 'Moody in the best way.'),
    (13, 23, 'Lighthouses are my favorite thing to see on a coast trip.'),
    (11, 24, 'That smell after the rain is the best.'),
    (14, 25, 'I want to live in this picture.'),
    (14, 26, 'Ha! Classic.'),
    (15, 27, 'The light in there is incredible.'),
    (DEMO, 27, 'Adding Yazd to my list.'),
    (11, 28, 'Route 50 energy.'),
    (2, 29, 'Huge! How close were you?'),
    (7, 29, 'Far, with a 400mm. Give them space.'),
    (3, 30, 'The last chair is always the best one.'),
    (5, 30, 'Which mountain?'),
    (DEMO, 30, 'Whistler, end of March. Soft snow all day.'),
    (9, 31, 'The petals on the path are a lovely touch.'),
    (5, 32, 'Finally! Nailed it.'),
    (12, 32, 'Wow. Settings?'),
    (13, 32, 'Tripod, f/11, about two seconds.'),
    (12, 33, 'Wine season!'),
    (7, 34, 'Go to Iceland in March. Best chance.'),
    (DEMO, 35, 'I need a beach day so badly.'),
    (6, 36, 'Very accurate surf posture.'),
    (12, 37, 'Pancake is perfect.'),
    (2, 38, 'Respect. I stayed in bed.'),
    (14, 39, 'The dog!'),
    (13, 40, 'This is the dream.'),
    (8, 41, 'So cheerful. Love the kite tail.'),
    (4, 42, 'Happy birthday to the little one!'),
    (15, 43, 'Calm and beautiful.'),
    (13, 44, 'Early mornings are the only quiet time there.'),
    (13, 45, 'The bridge cables are perfect.'),
    (3, 47, 'This is me in exactly three weeks.'),
    (10, 48, 'This looks like home.'),
    (2, 49, 'Taking this as a sign to go hiking.'),
    (6, 50, 'Take me there right now.'),
]

# Who follows whom: follower n -> [followed n]
FOLLOWS = {
    1: [2, 4, 6, 8, 9, 11],
    2: [1, 3, 6, 7, 11, 15],
    3: [1, 2, 7, 11],
    4: [1, 12, 14, 10],
    5: [1, 6, 13, 15, 8],
    6: [1, 2, 4, 5],
    7: [2, 3, 11],
    8: [9, 1, 15, 2],
    9: [8, 13, 5],
    10: [4, 12, 14, 2],
    11: [1, 2, 3, 7, 13],
    12: [4, 10, 14],
    13: [11, 9, 5, 15],
    14: [1, 10, 12, 4],
    15: [5, 8, 13, 3],
}

# The demo user's likes are fixed; everyone else's come from a fixed random
# seed, so every seed run (and `flask demo reset`) produces the same likes.
DEMO_LIKES = [1, 2, 3, 9, 15, 19, 27, 32, 35, 41]


def likes():
    """[(user n, post n)] with no duplicates and nobody liking their own post."""
    rnd = random.Random(2026)
    rows = [(DEMO, p) for p in DEMO_LIKES]
    others = [n for n in USERS if n != DEMO]
    for post, (owner, _) in POSTS.items():
        k = rnd.randint(2, 9)
        for user in rnd.sample([u for u in others if u != owner], k):
            rows.append((user, post))
    return rows
