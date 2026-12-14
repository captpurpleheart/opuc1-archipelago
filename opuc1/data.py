"""
One Piece Unlimited Cruise Part 1 (ROUPAF) - shared game data for the world and the client.
No Archipelago imports here, so the client and tests can load it directly.

Scope: Prologue, Thousand Sunny, Wooded Isle (Island 1), Gorge Isle (Island 2), Iceberg Isle (Island 3), Cave Isle
(Island 4) and Central Isle (final island). Every island is in every seed; the goal option only picks the boss that ends it.
"""
from typing import Dict, List, NamedTuple, Optional, Tuple

GAME = "One Piece Unlimited Cruise 1"
BASE_ID = 8_620_000

CHARACTERS = ["Monkey D. Luffy", "Roronoa Zoro", "Usopp", "Sanji", "Nami", "Tony Tony Chopper",
              "Nico Robin", "Franky", "Brook"]
SHORT = ["Luffy", "Zoro", "Usopp", "Sanji", "Nami", "Chopper", "Robin", "Franky", "Brook"]
CHAR_INDEX = {n: i for i, n in enumerate(SHORT)}

# ----------------------------------------------------------------------------------------------
# Moves. Short move id = record target id - character * 512 (0-31). Ids come from the game's
# lvl_xxx.bin tables (see project doc opuc-moves.md); charged / barrage forms were confirmed by
# the user in game where the table names were wrong (zor 16, nam 22, nam 25).
# ----------------------------------------------------------------------------------------------
STARTING_MOVES = {  # moves each character has from the start (their level-ups are checks)
    "Luffy": ["Gum Punch", "Gum Gum Whip"], "Zoro": ["Single Sword Rain Blade", "Triple Sword Oni Giri"],
    "Usopp": ["Death Blow Lead Star (1)"], "Sanji": ["Flanchet", "Longe & Poitrine"],
    "Nami": ["Wind and Waves"], "Chopper": ["Darn You!"], "Robin": ["Dos Fleur Lock"],
    "Franky": ["Uppercut"], "Brook": ["Up Slash"],
}

# (character, base move shown in location names) -> short move id
MOVE_IDS: Dict[Tuple[str, str], int] = {
    ("Luffy", "Gum Punch"): 0, ("Luffy", "Gum Gum Whip"): 1, ("Luffy", "Gum Gum Battle Axe"): 8,
    ("Luffy", "Gum Gum Gatling"): 3, ("Luffy", "Gum Gum Balloon"): 4, ("Luffy", "Gum Gum Cannon"): 9,
    ("Luffy", "Gum Gum Storm"): 6,
    ("Zoro", "Single Sword Rain Blade"): 0, ("Zoro", "Triple Sword Oni Giri"): 1,
    ("Zoro", "Single Sword Lion's Song"): 10, ("Zoro", "Dual Sword Phoenix of 72 Desires"): 3,
    ("Zoro", "Single Sword Flying Dragon Blaze"): 12, ("Zoro", "Triple Sword Demon Bull"): 13,
    ("Zoro", "Triple Sword Succession 3000 Worlds"): 6, ("Zoro", "Deadly 9 Swords Ashura Ichibugin"): 7,
    ("Usopp", "Death Blow Lead Star (1)"): 0, ("Usopp", "Death Blow Lead Star (2)"): 1,
    ("Usopp", "Death Blow Lead Star (3)"): 2, ("Usopp", "Impact"): 11, ("Usopp", "Usopp Pound"): 4,
    ("Usopp", "Caltrop Hell"): 13, ("Usopp", "Pachinko Chaos"): 6,
    ("Sanji", "Flanchet"): 0, ("Sanji", "Longe & Poitrine"): 1, ("Sanji", "Collier Shoot"): 2,
    ("Sanji", "Party Table Kick Course"): 11, ("Sanji", "Premier Hachis"): 12, ("Sanji", "Concassé"): 5,
    ("Sanji", "Veau Shot"): 6,
    ("Nami", "Wind and Waves"): 8, ("Nami", "Wintry Blast"): 9, ("Nami", "Whirlwind"): 5,
    ("Nami", "Thunder Ball"): 11, ("Nami", "Turbulent Air"): 12, ("Nami", "Thunderbolt Tempo"): 6,
    ("Nami", "White Rocking Horse 1"): 13,
    ("Chopper", "Darn You!"): 0, ("Chopper", "Charge!"): 1, ("Chopper", "Smash!"): 10,
    ("Chopper", "Heavy Press"): 4, ("Chopper", "Kick Launch!"): 12, ("Chopper", "Experiment"): 6,
    ("Robin", "Dos Fleur Lock"): 0, ("Robin", "Quatro Fleur Tower"): 1, ("Robin", "Seis Fleur Branch"): 2,
    ("Robin", "Ocho Fleur Spike"): 11, ("Robin", "Uno Fleur Cast"): 4, ("Robin", "Quatro Fleur Splash"): 13,
    ("Robin", "Infinite Fleur Amaryllis"): 6, ("Robin", "Cien Fleur Big Tree"): 14,
    ("Franky", "Uppercut"): 8, ("Franky", "Strong Right"): 1, ("Franky", "Master Nail"): 3,
    ("Franky", "Weapons Left"): 4, ("Franky", "Franky Boxing"): 12, ("Franky", "Ultimate Hammer"): 7,
    ("Franky", "Heavy Nunchaku"): 13,
    ("Brook", "Up Slash"): 0, ("Brook", "Prelude Au Fer"): 1, ("Brook", "Polka Remise"): 2,
    ("Brook", "Gavotte Bond En Avant"): 3, ("Brook", "Fun Waltz"): 4, ("Brook", "Humming March"): 5,
    ("Brook", "Three Verse Arrow Notch Slice"): 6, ("Brook", "Lullaby Parry"): 7,
}

# Move level-up locations: (character, move, items needed besides the character).
# Levels 2-5 of each move are checks. Transformation supers (Gear Second, Diable Jambe, Sogeking,
# Rumble Ball) start maxed, so they have none.
MOVE_LOCATIONS: List[Tuple[str, str, Tuple[Tuple[str, int], ...]]] = [
    ("Luffy", "Gum Punch", ()), ("Luffy", "Gum Gum Whip", ()),
    ("Luffy", "Gum Gum Battle Axe", (("Luffy - Progressive Gum Gum Battle Axe", 1),)),
    ("Luffy", "Gum Gum Gatling", (("Luffy - Progressive Gum Gum Gatling", 1),)),
    ("Luffy", "Gum Gum Balloon", (("Luffy - Progressive Gum Gum Balloon", 1),)),
    ("Luffy", "Gum Gum Cannon", (("Luffy - Gum Gum Cannon", 1),)),
    ("Luffy", "Gum Gum Storm", (("Luffy - Gum Gum Storm", 1),)),
    ("Zoro", "Single Sword Rain Blade", ()), ("Zoro", "Triple Sword Oni Giri", ()),
    ("Zoro", "Single Sword Lion's Song", (("Zoro - Progressive Single Sword Lion's Song", 1),)),
    ("Zoro", "Dual Sword Phoenix of 72 Desires", (("Zoro - Dual Sword Phoenix of 72 Desires", 1),)),
    ("Zoro", "Single Sword Flying Dragon Blaze", (("Zoro - Single Sword Flying Dragon Blaze", 1),)),
    ("Zoro", "Triple Sword Demon Bull", (("Zoro - Triple Sword Demon Bull", 1),)),
    ("Zoro", "Triple Sword Succession 3000 Worlds", (("Zoro - Triple Sword Succession 3000 Worlds", 1),)),
    ("Zoro", "Deadly 9 Swords Ashura Ichibugin", (("Zoro - Deadly 9 Swords Ashura Ichibugin", 1),)),
    ("Usopp", "Death Blow Lead Star (1)", ()),
    ("Usopp", "Death Blow Lead Star (2)", (("Usopp - Progressive Death Blow Lead Star", 1),)),
    ("Usopp", "Death Blow Lead Star (3)", (("Usopp - Progressive Death Blow Lead Star", 2),)),
    ("Usopp", "Impact", (("Impact Dial", 1),)),
    ("Usopp", "Usopp Pound", (("Usopp - Usopp Pound", 1),)),
    ("Usopp", "Caltrop Hell", (("Usopp - Caltrop Hell", 1),)),
    ("Usopp", "Pachinko Chaos", (("Usopp - Pachinko Chaos", 1),)),
    ("Sanji", "Flanchet", ()), ("Sanji", "Longe & Poitrine", ()),
    ("Sanji", "Collier Shoot", (("Sanji - Collier Shoot", 1),)),
    ("Sanji", "Party Table Kick Course", (("Sanji - Progressive Party Table Kick Course", 1),)),
    ("Sanji", "Premier Hachis", (("Sanji - Premier Hachis", 1),)),
    ("Sanji", "Concassé", (("Sanji - Concassé", 1),)),
    ("Sanji", "Veau Shot", (("Sanji - Veau Shot", 1),)),
    ("Nami", "Wind and Waves", ()),
    ("Nami", "Wintry Blast", (("Nami - Wintry Blast", 1),)),
    ("Nami", "Whirlwind", (("Nami - Whirlwind", 1),)),
    ("Nami", "Thunder Ball", (("Progressive Clima-Tact", 1),)),
    ("Nami", "Turbulent Air", (("Nami - Turbulent Air", 1),)),
    ("Nami", "Thunderbolt Tempo", (("Nami - Thunderbolt Tempo", 1),)),
    ("Nami", "White Rocking Horse 1", (("Jet Dial", 1),)),
    ("Chopper", "Darn You!", ()),
    ("Chopper", "Charge!", (("Chopper - Progressive Charge!", 1),)),
    ("Chopper", "Smash!", (("Chopper - Smash!", 1),)),
    ("Chopper", "Heavy Press", (("Chopper - Heavy Press", 1),)),
    ("Chopper", "Kick Launch!", (("Chopper - Kick Launch!", 1),)),
    ("Chopper", "Experiment", (("Experiment Equipment", 1),)),
    ("Robin", "Dos Fleur Lock", ()),
    # a combo's third hit needs its second: Quatro then Seis come from one progressive item
    ("Robin", "Quatro Fleur Tower", (("Robin - Progressive Fleur Combo", 1),)),
    ("Robin", "Seis Fleur Branch", (("Robin - Progressive Fleur Combo", 2),)),
    ("Robin", "Ocho Fleur Spike", (("Robin - Ocho Fleur Spike", 1),)),
    ("Robin", "Uno Fleur Cast", (("Robin - Uno Fleur Cast", 1),)),
    ("Robin", "Quatro Fleur Splash", (("Robin - Quatro Fleur Splash", 1),)),
    ("Robin", "Infinite Fleur Amaryllis", (("Robin - Infinite Fleur Amaryllis", 1),)),
    ("Robin", "Cien Fleur Big Tree", (("Robin - Cien Fleur Big Tree", 1),)),
    ("Franky", "Uppercut", ()),
    ("Franky", "Strong Right", (("Franky - Progressive Strong Right", 1),)),
    ("Franky", "Master Nail", (("Franky - Master Nail", 1),)),
    ("Franky", "Weapons Left", (("Franky - Progressive Weapons Left", 1),)),
    ("Franky", "Franky Boxing", (("Franky - Franky Boxing", 1),)),
    ("Franky", "Ultimate Hammer", (("Franky - Ultimate Hammer", 1),)),
    ("Franky", "Heavy Nunchaku", (("Heavy Nunchaku", 1),)),
    ("Brook", "Up Slash", ()),
    ("Brook", "Prelude Au Fer", (("Brook - Progressive Sword Combo", 1),)),
    ("Brook", "Polka Remise", (("Brook - Progressive Sword Combo", 2),)),
    ("Brook", "Gavotte Bond En Avant", (("Brook - Gavotte Bond en Avant", 1),)),
    ("Brook", "Fun Waltz", (("Brook - Progressive Fun Waltz", 1),)),
    ("Brook", "Humming March", (("Brook - Humming March", 1),)),
    ("Brook", "Three Verse Arrow Notch Slice", (("Brook - Three Verse Arrow Notch Slice", 1),)),
    ("Brook", "Lullaby Parry", (("Steel Violin Strings", 1),)),
]
MOVE_LEVELS = (2, 3, 4, 5)

# ----------------------------------------------------------------------------------------------
# Items. kind / data tell the client what to do. count = copies in the pool.
# ----------------------------------------------------------------------------------------------
PROG, PROG_SKIP, USEFUL, FILLER = "progression", "progression_skip_balancing", "useful", "filler"


class ItemDef(NamedTuple):
    name: str
    cls: str
    count: int
    kind: str
    data: object = None


ITEMS: List[ItemDef] = []


def _add(name, cls, count, kind, data=None):
    ITEMS.append(ItemDef(name, cls, count, kind, data))


# Straw Hats (one is given at the start, chosen by option)
for _i, _n in enumerate(CHARACTERS):
    _add(_n, PROG, 1, "character", _i)

# Move unlocks: data = (character index, [short move id given by copy 1, copy 2, ...])
_MOVE_ITEMS = [
    ("Luffy - Gum Gum Kusarigama", 0, [16]), ("Luffy - Gum Gum Whip (Charged)", 0, [17]),
    ("Luffy - Progressive Gum Gum Battle Axe", 0, [8, 24]), ("Luffy - Progressive Gum Gum Gatling", 0, [3, 19]),
    ("Luffy - Progressive Gum Gum Balloon", 0, [4, 20]), ("Luffy - Gum Gum Cannon", 0, [9]),
    ("Luffy - Gum Gum Storm", 0, [6]), ("Luffy - Gear Second", 0, [7]),
    ("Zoro - Triple Sword Oni Giri (Charged)", 1, [16]), ("Zoro - Progressive Single Sword Lion's Song", 1, [10, 25]),
    ("Zoro - Dual Sword Phoenix of 72 Desires", 1, [3]), ("Zoro - Single Sword Flying Dragon Blaze", 1, [12]),
    ("Zoro - Triple Sword Demon Bull", 1, [13]), ("Zoro - Triple Sword Succession 3000 Worlds", 1, [6]),
    ("Zoro - Deadly 9 Swords Ashura Ichibugin", 1, [7]),
    ("Usopp - Progressive Death Blow Lead Star", 2, [1, 2]), ("Usopp - Usopp Pound", 2, [4]),
    ("Usopp - Caltrop Hell", 2, [13]), ("Usopp - Pachinko Chaos", 2, [6]),
    ("Sanji - Collier Shoot", 3, [2]), ("Sanji - Progressive Party Table Kick Course", 3, [11, 26]),
    ("Sanji - Premier Hachis", 3, [12]), ("Sanji - Concassé", 3, [5]), ("Sanji - Veau Shot", 3, [6]),
    ("Sanji - Diable Jambe", 3, [7]),
    ("Nami - Cool Ball & Heat Ball", 4, [22]), ("Nami - Wintry Blast", 4, [9]), ("Nami - Turbulent Air", 4, [12]),
    ("Nami - Whirlwind", 4, [5]), ("Nami - Thunderbolt Tempo", 4, [6]),
    ("Chopper - Progressive Charge!", 5, [1, 15]), ("Chopper - Smash!", 5, [10]), ("Chopper - Heavy Press", 5, [4]),
    ("Chopper - Kick Launch!", 5, [12]),
    ("Robin - Dos Fleur Lock (Charged)", 6, [15]),
    ("Robin - Progressive Fleur Combo", 6, [1, 2]), ("Robin - Ocho Fleur Spike", 6, [11]), ("Robin - Uno Fleur Cast", 6, [4]),
    ("Robin - Quatro Fleur Splash", 6, [13]), ("Robin - Infinite Fleur Amaryllis", 6, [6]),
    ("Robin - Cien Fleur Big Tree", 6, [14]),
    ("Franky - Triangle Jacker", 7, [22]), ("Franky - Progressive Strong Right", 7, [1, 15]),
    ("Franky - Master Nail", 7, [3]), ("Franky - Progressive Weapons Left", 7, [4, 18]),
    ("Franky - Franky Boxing", 7, [12]), ("Franky - Ultimate Hammer", 7, [7]),
    ("Brook - Aubade Coup Droit", 8, [15]),
    ("Brook - Progressive Sword Combo", 8, [1, 2, 17]), ("Brook - Gavotte Bond en Avant", 8, [3]),
    ("Brook - Progressive Fun Waltz", 8, [4, 19]), ("Brook - Humming March", 8, [5]),
    ("Brook - Three Verse Arrow Notch Slice", 8, [6]),
]
# Moves that make bamboo / vines cuttable ("sharp attacks") are full progression.
SHARP_MOVE_ITEMS = {"Usopp - Caltrop Hell", "Robin - Uno Fleur Cast", "Franky - Master Nail",
                    "Franky - Triangle Jacker"}
for _n, _c, _ids in _MOVE_ITEMS:
    _add(_n, PROG if _n in SHARP_MOVE_ITEMS else PROG_SKIP, len(_ids), "move", (_c, _ids))

# Abilities: data = (character index, ability slot 0/1/2). Slot 2 = Determination (5 levels).
_ABILITIES = [
    ("Luffy", "Gum Gum Body", "Gum Gum Power"), ("Zoro", "Master Swordsman", "Secrets of the Blade"),
    ("Usopp", "Battle Strategy", "Art of Development"), ("Sanji", "Black Leg", "Art of Cooking"),
    ("Nami", "Cat Burglar", "Weather Forecast"), ("Chopper", "First Aid", "Art of Compounding"),
    ("Robin", "Flower Flower Power", "Overwhelm"), ("Franky", "Iron Man", "Art of Supplying"),
    ("Brook", "Light Weight", "Speed Sword"),
]
# (Franky's Supply is "Art of Supplying" since 0.30.0, same item id: its levels open Franky's Supplies recipes)
ART_ITEMS = {"Usopp - Progressive Art of Development", "Sanji - Progressive Art of Cooking",
             "Chopper - Progressive Art of Compounding", "Franky - Progressive Art of Supplying"}
for _ci, (_c, _a0, _a1) in enumerate(_ABILITIES):
    for _slot, _a in ((0, _a0), (1, _a1)):
        _n = f"{_c} - Progressive {_a}"
        _add(_n, PROG if _n in ART_ITEMS else USEFUL, 3, "ability", (_ci, _slot))
    _add(f"{_c} - Progressive Determination", USEFUL, 5, "ability", (_ci, 2))

# Co-op moves: data = co-op requirement record index the client opens (opuc-coop-moves.md).
_add("Gum Gum 300 Pound Cannon", PROG_SKIP, 1, "coop", {"record": 2})
_add("Uso/Cho Hammer Comet", PROG_SKIP, 1, "coop", {"record": 3, "item": 177})
_add("Certificate", PROG_SKIP, 1, "coop", {"record": 1, "item": 179})

# Tools and key items. data = {"item": game item id (or per-copy list), "move": (char, id)}
_add("Pickaxe", PROG, 1, "key", {"item": 1})
_add("Broken Bug-Catcher Net", PROG, 1, "key", {"item": 3})   # repaired with the vanilla Workshop recipe
_add("Fishing Rod", PROG, 1, "key", {"item": 6})
_add("Progressive Fishing Rod Level", PROG_SKIP, 30, "rod_level")   # copies set by the rod_upgrade_items option
_add("Progressive Fishing Rod Line", PROG_SKIP, 30, "rod_line")
_add("Progressive Vacuum Cleaner", PROG, 2, "vacuum")           # 1: Vacuum (item 8), 2: Power Vacuum
for _n, _gid in [("Steel Chain", 87), ("Enhanced Reel", 89), ("Ultimate Reel", 90), ("Mystery Gadget", 91),
                 ("Garment Box", 92), ("Vision Dial", 93), ("Tone Dial", 94), ("Mask Fragment", 96)]:
    # Garment Box opens no recipe / move location (user, 2026-10-19)
    # Garment Box opens no recipe / move location (user, 2026-10-19); Vision / Tone Dial aren't used by any recipe
    # in logic (user, 0.23.0: useful)
    _add(_n, USEFUL if _n in ("Garment Box", "Vision Dial", "Tone Dial") else PROG_SKIP, 1, "key", {"item": _gid})
_add("Jet Dial", PROG_SKIP, 1, "key", {"item": 95, "move": (4, 13)})
_add("Progressive Item Bag Upgrade", USEFUL, 2, "key", {"item": [162, 163]})
_add("Progressive Palette Upgrade", USEFUL, 2, "key", {"item": [164, 165]})
_add('Giant Slingshot "Kabuto"', PROG_SKIP, 1, "key", {"item": 170, "move": (2, 15)})
_add("Rumble Ball", PROG_SKIP, 1, "key", {"item": 171, "move": (5, 7)})
_add("Impact Dial", PROG_SKIP, 1, "key", {"item": 172, "move": (2, 11)})
_add("Experiment Equipment", PROG_SKIP, 1, "key", {"item": 173, "move": (5, 6)})
_add("Heavy Nunchaku", PROG_SKIP, 1, "key", {"item": 174, "move": (7, 13)})
_add("Steel Violin Strings", PROG_SKIP, 1, "key", {"item": 175, "move": (8, 7)})
_add("Sogeking Mask", PROG_SKIP, 1, "key", {"item": 176, "move": (2, 14)})
_add("Progressive Clima-Tact", PROG_SKIP, 2, "clima")           # 1: Clima-Tact Repair (178) + Thunder Ball, 2: Thunder Ball repeat (nam 25)
_add("Crystal", PROG_SKIP, 1, "key", {"item": 62})

# Systems
_add("Usopp's Workshop", PROG, 1, "room", "workshop")
_add("Sanji's Kitchen", PROG, 1, "room", "kitchen")
_add("Chopper's Pharmacy", PROG, 1, "room", "pharmacy")
_add("Progressive Gabri Level", PROG, 13, "gabri")

# Shrine / build site access: data = shrine id. Locked shrines get an impossible Energy cost.
SHRINE_ACCESS = {
    "Wooded Isle Shrine 1 Access": 103, "Wooded Isle Shrine 2 Access": 100, "Wooded Isle Shrine 3 Access": 101,
    "Wooded Isle Building Site 1 Access": 111, "Wooded Isle Building Site 2 Access": 112,
    "Wooded Isle Building Site 3 Access": 113, "Wooded Isle Building Site 4 Access": 114,
}
for _n, _sid in SHRINE_ACCESS.items():
    _add(_n, PROG if _sid in (103, 100, 101, 111, 112) else PROG_SKIP, 1, "shrine", _sid)

# Treasure map fragments in this test (Map 2 -> Flour chest, Map 8 -> Steel Chain chest)
for _k in range(4):
    _add(f"Map 2, Fragment {_k + 1}", PROG_SKIP, 1, "key", {"item": 194 + _k})
for _k in range(3):
    _add(f"Map 8, Fragment {_k + 1}", PROG_SKIP, 1, "key", {"item": 215 + _k})

# Filler: (name, game item id, weight). Stronger food / medicine is rarer.
FILLER_ITEMS: List[Tuple[str, int, float]] = [
    ("Hardtack Ration", 161, 10), ("Healing Capsule", 18, 10), ("Stamina Capsule", 20, 10),
    ("Angel Omelette", 140, 8), ("Broiled Killifish", 141, 8), ("Large Mushroom Salad", 142, 8),
    ("Seagull Bone Soup", 143, 8),
    ("Dual-Action Capsule", 22, 6), ("Healing Tonic", 17, 5), ("Stamina Tonic", 19, 5),
    ("Mock Cherry Pie", 144, 5), ("Simmered Ecrevisse", 145, 5), ("Pirate Shaved Ice", 146, 5),
    ("Shrimp with Tartar Sauce", 147, 5), ("Saury Full Course", 157, 5), ("Pirate's Lunch", 160, 5),
    ("Kuwagata", 28, 4),
    ("Dual-Action Tonic", 21, 3), ("Spicy Miso Shark's Fin", 149, 3), ("Octopus Dumplings", 150, 3),
    ("Sauteed Tuna Steak", 156, 3), ("Baked Stone Stew", 158, 3), ("Special Pirate Soda", 159, 3),
    ("Ancient-Recipe Soup", 151, 3), ("Stamina Stew", 148, 2), ("Sashimi Assortment", 152, 2),
    ("Restorative Drug", 24, 1), ("Revival Elixir", 23, 1), ("Meat-Lover's Delight", 153, 1),
    ("Roasted Meat Festival", 154, 1), ("Giant Shell Boat", 155, 1),
]
# Small (x3) and Large (x5) packages of every food / medicine above (and the Kuwagata), rarer than single
# ones, plus the six Gabri orbs (singles only). Appended after the singles so earlier item IDs stay put.
PACKAGES = (("Small Package of", 3, 0.5), ("Large Package of", 5, 0.25))
_singles = list(FILLER_ITEMS)
for _prefix, _count, _scale in PACKAGES:
    for _n, _gid, _w in _singles:
        FILLER_ITEMS.append((f"{_prefix} {_n}", _gid, _w * _scale))
FILLER_ITEMS += [("Red Orb", 80, 3), ("Blue Orb", 81, 3), ("White Orb", 82, 3), ("Green Orb", 83, 3),
                 ("Black Orb", 84, 3), ("Gold Orb", 85, 3)]
# Filler groups for the weighting options (game item ids)
FOOD_IDS = set(range(140, 162))
MEDICINE_IDS = set(range(17, 25))


def filler_group(gid: int) -> str:
    return "food" if gid in FOOD_IDS else "medicine" if gid in MEDICINE_IDS else "other"


# Filler that a shrine asks for (event/epoint/zone*.bin): never in the pool, so filler can't let a player
# activate a shrine before logic expects it (user, 2026-10-22). The items keep their ids.
SHRINE_OFFERING_FILLER = {"Healing Capsule", "Stamina Tonic", "Mock Cherry Pie", "Dual-Action Tonic"}
FILLER_COUNTS: Dict[str, int] = {f"{p} {n}": c for p, c, _s in PACKAGES for n, _g, _w in _singles}
for _n, _gid, _w in FILLER_ITEMS:
    _add(_n, FILLER, 0, "filler", {"item": _gid, "count": FILLER_COUNTS.get(_n, 1)})

# ---- Island 2 update (0.16.0): added after the filler so earlier item ids keep their numbers.
# ISLAND_2_ITEMS are only in the pool when Gorge Isle is in the seed (goal option).
GORGE_SHRINE_ACCESS = {
    "Gorge Isle Shrine 1 Access": 200, "Gorge Isle Shrine 2 Access": 201,
    "Gorge Isle Build Site 1 Access": 211, "Gorge Isle Build Site 2 Access": 212,
    "Gorge Isle Build Site 3 Access": 213, "Gorge Isle Build Site 4 Access": 214,
    "Gorge Isle Build Site 5 Access": 215, "Gorge Isle Build Site 6 Access": 216,
}
for _n, _sid in GORGE_SHRINE_ACCESS.items():
    _add(_n, PROG if _sid in (200, 201, 211, 212, 213) else PROG_SKIP, 1, "shrine", _sid)
SHRINE_ACCESS.update(GORGE_SHRINE_ACCESS)
# The Wherever Cannon (Sunny shrine 1010): its build site appears on Wooded Isle after reaching Gorge Isle (user)
_add("Thousand Sunny Build Site 1 Access", PROG_SKIP, 1, "shrine", 1010)
SHRINE_ACCESS["Thousand Sunny Build Site 1 Access"] = 1010
for _k in range(4):
    _add(f"Map 1, Fragment {_k + 1}", PROG_SKIP, 1, "key", {"item": 190 + _k})
for _k in range(5):
    _add(f"Map 4, Fragment {_k + 1}", PROG_SKIP, 1, "key", {"item": 201 + _k})
for _k in range(3):
    _add(f"Map 6, Fragment {_k + 1}", PROG_SKIP, 1, "key", {"item": 209 + _k})
# Log Poses open islands in the Next Island menu (the Wooded Isle is always open)
_add("Gorge Isle, The Cliff Ruins", PROG, 1, "island", 2)   # was "the Ruined Path" (0.21.0)
_add("Central Isle, New Beginnings", PROG, 1, "island", 5)
# The Final Door (shrine 500): locked (impossible cost) until this item; only in the pool with goal doom_guardian.
# 1.1.4 (user): renamed "The Final Door" -> "Central Isle Shrine Access" (same id), like the other access items.
FINAL_DOOR_ITEM = "Central Isle Shrine Access"
_add(FINAL_DOOR_ITEM, PROG, 1, "shrine", 500)
SHRINE_ACCESS[FINAL_DOOR_ITEM] = 500
ISLAND_5_ITEMS = {"Central Isle, New Beginnings", FINAL_DOOR_ITEM}
ISLAND_2_ITEMS = set(GORGE_SHRINE_ACCESS) | {"Thousand Sunny Build Site 1 Access",
                                             "Gorge Isle, The Cliff Ruins"} | {f"Map {m}, Fragment {k + 1}" for m, n in ((1, 4), (4, 5), (6, 3))
                                               for k in range(n)}
# ---- Island 3 update (0.21.0, user's notes 2026-10-28): Iceberg Isle. Added last so earlier ids stay.
ICEBERG_SHRINE_ACCESS = {
    "Iceberg Isle Shrine 1 Access": 300, "Iceberg Isle Shrine 2 Access": 301,
    "Iceberg Isle Build Site 1 Access": 311, "Iceberg Isle Build Site 2 Access": 312,
    "Iceberg Isle Build Site 3 Access": 313, "Iceberg Isle Build Site 4 Access": 314,   # 3 / 4: Mole, not in logic
}
for _n, _sid in ICEBERG_SHRINE_ACCESS.items():
    _add(_n, PROG if _sid in (300, 301, 311, 312) else PROG_SKIP, 1, "shrine", _sid)
SHRINE_ACCESS.update(ICEBERG_SHRINE_ACCESS)
for _k in range(3):
    _add(f"Map 3, Fragment {_k + 1}", PROG_SKIP, 1, "key", {"item": 198 + _k})   # Vision Dial chest 13700
_add("Iceberg Isle, Unexplored Ice Region", PROG, 1, "island", 3)
BUILD_SITE_IDS = {sid for sid in SHRINE_ACCESS.values() if sid % 100 >= 10}

# Treasure maps in this world: map name -> its fragment item names
MAP_FRAGMENT_GROUPS: Dict[str, List[str]] = {}
for _i in ITEMS:
    if _i.name.startswith("Map ") and ", Fragment " in _i.name:
        MAP_FRAGMENT_GROUPS.setdefault(_i.name.split(",")[0], []).append(_i.name)

# ---- Traps (0.21.6): filler with option include_traps. data = status id (docs/status_effects.md); the client hits
# the current Straw Hat with it through the pending hit record, one trap at a time.
TRAP = "trap"
TRAP_ITEMS: Dict[str, int] = {"Burn Trap": 0, "Frozen Trap": 1, "Poison Trap": 3, "Paralysis Trap": 4,
                              "Sleep Trap": 5, "Stun Trap": 7, "Heat Trap": 9}
for _n, _sid in TRAP_ITEMS.items():
    _add(_n, TRAP, 0, "trap", _sid)
# 0.22.1: the Heat Trap set Sanji's Diable Jambe state (status 9 = heat), not an SP drain (user). Kept so its item id
# stays; never placed, and the client ignores it.
RETIRED_TRAPS = {"Heat Trap"}
ACTIVE_TRAPS = [n for n in TRAP_ITEMS if n not in RETIRED_TRAPS]

# ---- Island 4 update (0.27.0): Cave Isle (docs/island4_scope.md, user's notes 2026-11-06). Added last so earlier
# item ids stay. Moles (Cave Isle Part 2, Bug-Catcher Net) also put every island's Obstructed Paths in logic.
CAVE_LOG_POSE = "Cave Isle, The Underwater Passage"
_add(CAVE_LOG_POSE, PROG, 1, "island", 4)
CAVE_SHRINE_ACCESS = {
    "Cave Isle Shrine 1 Access": 400, "Cave Isle Shrine 2 Access": 401,
    "Cave Isle Build Site 1 Access": 411, "Cave Isle Build Site 2 Access": 412,
}
for _n, _sid in CAVE_SHRINE_ACCESS.items():
    _add(_n, PROG if _sid in (400, 401, 411) else PROG_SKIP, 1, "shrine", _sid)
SHRINE_ACCESS.update(CAVE_SHRINE_ACCESS)
# Treasure maps whose dig spots are now in logic: Map 5 (Cave Isle Pure Iron Ore chest 14703), Map 7 (Tone Dial
# chest 14701), Map 9 (Iceberg Isle Revival Elixir chest 13702), Map 10 (Wooded Isle Ultimate Reel chest 11703).
for _m, _first, _n in ((5, 206, 3), (7, 212, 3), (9, 218, 3), (10, 221, 5)):
    for _k in range(_n):
        _add(f"Map {_m}, Fragment {_k + 1}", PROG_SKIP, 1, "key", {"item": _first + _k})
# ---- 0.28.0: Gabri Energy colours as items (option gabri_energy_items: per_colour). Order = the game's Energy slots
# (Red, Green, Blue, White, Black, Gold). Per colour, Gabri starts with 1 Blue bar (enough for the Prologue shrine;
# user) and nothing else. Copies: gabri_level_items 10 -> one bar each (Blue 9), 5 -> two bars each (Blue 5, the last
# one only fills it to 10).
GABRI_COLOURS = ["Red", "Green", "Blue", "White", "Black", "Gold"]
GABRI_START_BARS = [0, 0, 1, 0, 0, 0]
GABRI_COLOUR_ITEMS = [f"Progressive Gabri Level ({_c})" for _c in GABRI_COLOURS]
for _ci, _n in enumerate(GABRI_COLOUR_ITEMS):
    _add(_n, PROG, 10 - GABRI_START_BARS[_ci], "gabri_colour", _ci)


# Starting Gabri Energy (0.30.0): 0 vanilla (3 Blue bars), 1 one_blue_energy (1 Blue: 0.28.0 - 0.29.x seeds, which
# have no such slot data key), 2 all_energy (1 bar of every colour)
GABRI_START_MODES = {0: [0, 0, 3, 0, 0, 0], 1: [0, 0, 1, 0, 0, 0], 2: [1, 1, 1, 1, 1, 1]}


def gabri_start_bars(start_mode: int = 1) -> List[int]:
    return GABRI_START_MODES.get(start_mode, GABRI_START_MODES[1])


def gabri_bars_per_item(items_mode: int) -> int:
    """gabri_level_items: 10 / 15 -> one bar per item, 5 -> two."""
    return 2 if items_mode == 5 else 1


def gabri_max_bars(items_mode: int) -> int:
    """Bars a colour goes up to: 10, or 15 with gabri_level_items 15 (0.31.0)."""
    return 15 if items_mode == 15 else 10


def gabri_colour_copies(colour: int, items_mode: int, start_mode: int = 1) -> int:
    """Copies of a colour's item; the starting bars count, so every colour ends at its cap."""
    return -(-(gabri_max_bars(items_mode) - gabri_start_bars(start_mode)[colour]) // gabri_bars_per_item(items_mode))


def gabri_colour_bars(colour: int, copies: int, items_mode: int, start_mode: int = 1) -> int:
    return min(gabri_max_bars(items_mode),
               gabri_start_bars(start_mode)[colour] + copies * gabri_bars_per_item(items_mode))


# ---- 0.30.0: Franky's Supplies (option franky_supplies): the unused dev2 recipe set as Franky's own menu, opened by
# its item (option franky_supplies_unlock). Old Gold Coins (game item 79) as filler: 2+ are bundles.
_add("Franky's Supplies", PROG, 1, "room", "franky")
# 0.31.0 (user): like the other filler, a single and Small (x3) / Large (x5) packages. (0.30.x had 1-5 coins; the
# 4 / 5 coin ids were the last items and are gone, the 2 / 3 coin ids are the packages now.)
COIN_FILLER = [("Old Gold Coin", 1, 3.0), ("Small Package of Old Gold Coins", 3, 1.5),
               ("Large Package of Old Gold Coins", 5, 0.75)]
OLD_GOLD_COIN = 79
for _n, _c, _w in COIN_FILLER:
    _add(_n, FILLER, 0, "filler", {"item": OLD_GOLD_COIN, "count": _c})
    FILLER_ITEMS.append((_n, OLD_GOLD_COIN, _w))
    if _c > 1:
        FILLER_COUNTS[_n] = _c
# 0.34.0 (user): option wherever_cannon_unlock own_item / start_with - the finished Wherever Cannon as an item instead
# of the Sunny's build site (shrine 1010) and its access item; the client runs the build-finished event 10010.
_add("The Wherever Cannon", PROG_SKIP, 1, "cannon")
BUILD_SITE_IDS = {sid for sid in SHRINE_ACCESS.values() if sid % 100 >= 10}
MAP_FRAGMENT_GROUPS = {}
for _i in ITEMS:
    if _i.name.startswith("Map ") and ", Fragment " in _i.name:
        MAP_FRAGMENT_GROUPS.setdefault(_i.name.split(",")[0], []).append(_i.name)

ITEM_TABLE: Dict[str, ItemDef] = {i.name: i for i in ITEMS}
ITEM_IDS: Dict[str, int] = {i.name: BASE_ID + n for n, i in enumerate(ITEMS)}

# ----------------------------------------------------------------------------------------------
# Locations. check = how the client detects it:
#   ("flag", n)          EventScriptEndFlag n turns on
#   ("chest", id)        treasure chest opened marker
#   ("shrine", id)       shrine / build site activated (state bit 0x02)
#   ("craft", room, row) recipe made bit (state & 0x08)
#   ("move", char, id, level)  move level reaches level
#   ("coop", co-op, level)     co-op move level reaches level
# ----------------------------------------------------------------------------------------------


class LocDef(NamedTuple):
    name: str
    region: str
    check: tuple


LOCATIONS: List[LocDef] = []


def _loc(name, region, check):
    LOCATIONS.append(LocDef(name, region, check))


for _c, _m, _req in MOVE_LOCATIONS:
    for _lv in MOVE_LEVELS:
        # Enemies don't respawn in the Prologue, so levelling moves needs Wooded Isle Part 1 in logic. (Level 2
        # of a starting move used to be Prologue logic, but a player who switches to a received character
        # can miss it; user 2026-10-19.)
        _loc(f"{_c} - {_m} Level {_lv}", "Wooded Isle Part 1", ("move", CHAR_INDEX[_c], MOVE_IDS[(_c, _m)], _lv))

_loc("Prologue Part 1 - Mud Puppet Ambush", "Prologue Part 1", ("flag", 11251))
_loc("Prologue Part 1 - Marine Ambush", "Prologue Part 1", ("flag", 11253))
_loc("Prologue Part 2 - Mud Puppet Ambush", "Prologue Part 2", ("flag", 11261))
_loc("Prologue Part 3 - Mud Puppet Ambush", "Prologue Part 3", ("flag", 11271))
_loc("Wooded Isle Shrine - An Odd Stone & A Strange Creature", "Prologue Part 3", ("shrine", 103))
_loc("First Step on the Thousand Sunny", "Wooded Isle Part 1", ("flag", 11990))
_loc("Thousand Sunny - Broken Bug-Catcher Net Chest", "Thousand Sunny", ("chest", 10851))
_loc("Thousand Sunny - Vacuum Cleaner Chest", "Thousand Sunny", ("chest", 10859))
_loc('Wooded Isle Monument - "Far, Far Away"', "Wooded Isle Part 1", ("flag", 11652))
_loc("Wooded Isle - Nectar Chest", "Wooded Isle Part 1", ("chest", 11700))
_loc("Wooded Isle - Restorative Drug Chest", "Wooded Isle Part 1", ("chest", 11704))
_loc("Wooded Isle - Steel Chain Chest", "Wooded Isle Part 1", ("chest", 11701))
_loc("Wooded Isle - Crystal Chest", "Prologue Part 3", ("chest", 11707))   # Prologue logic (user, 0.28.0)
_loc("Wooded Isle Shrine - An Enormous Boulder", "Wooded Isle Part 1", ("shrine", 100))
_loc('Wooded Isle Mid Boss - "Tyrant" Bartholomew Kuma', "Wooded Isle Mid-Boss", ("flag", 11301))
_loc("Wooded Isle - Gabri Level Up Event 1", "Wooded Isle Mid-Boss", ("flag", 11303))
_loc("Wooded Isle - Green Orb Chest", "Wooded Isle Mid-Boss", ("chest", 11705))
_loc("Wooded Isle - Enforcer Ambush", "Wooded Isle Part 2", ("flag", 11281))
_loc('Wooded Isle Monument - "Eternity"', "Wooded Isle Part 2", ("flag", 11651))
_loc("Wooded Isle Build Site - An Unclimbable Area", "Wooded Isle Part 2", ("shrine", 111))
_loc("Wooded Isle - Flour Chest", "An Unclimbable Area", ("chest", 11702))
_loc("Wooded Isle Shrine - What Lies Asleep in the Amber", "Wooded Isle Part 2", ("shrine", 101))
_loc("Wooded Isle Build Site - An Incomplete Path", "Wooded Isle Part 2 (Right)", ("shrine", 112))
_loc("Wooded Isle Secret Boss - Buggy the Clown", "An Incomplete Path", ("flag", 11401))
_loc("Wooded Isle - Gabri Level Up Event 3", "An Incomplete Path", ("flag", 11403))
_loc("Wooded Isle - Sea King Fin Chest", "An Incomplete Path", ("chest", 11706))

# Goal (option "goal"): the boss that ends the game (event, no location id). Every island is in every seed.
ENERU = 'Wooded Isle Island Boss - "God" Eneru'          # EventScriptEndFlag 11351
MORIA = "Gorge Isle Island Boss - Gecko Moria"            # EventScriptEndFlag 12351
FINAL_BOSS = "Central Isle - Doom Guardian Defeated"                  # 15020/15030, GameClear ([0x8068A298]+6)
AOKIJI = 'Iceberg Isle Island Boss - "Aokiji" Kuzan'                # EventScriptEndFlag 13355 (0.21.0)
BLACKBEARD = 'Cave Isle Island Boss - "Blackbeard" Marshall D. Teach'   # EventScriptEndFlag 14351 (0.27.0)
GOALS = {0: (ENERU, 11351, "Island Boss"), 1: (MORIA, 12351, "Gorge Isle Island Boss"),
         2: (FINAL_BOSS, 15030, "Central Isle"), 3: (AOKIJI, 13355, "Iceberg Isle Island Boss"),
         4: (BLACKBEARD, 14351, "Cave Isle Island Boss")}
GOAL_EVENT, GOAL_FLAG = ENERU, 11351   # defaults for older slot data
# Extra Final Door Requirement (0.31.0): the Mid / Island Bosses, and the Secret Bosses (location names)
MID_ISLAND_BOSSES = ['Wooded Isle Mid Boss - "Tyrant" Bartholomew Kuma', ENERU, "Gorge Isle Mid Boss - Captain Kuro",
                     "Gorge Isle Mid Boss - Don Krieg", MORIA, 'Iceberg Isle Mid Boss - "Tin-Plate" Wapol',
                     "Iceberg Isle Island Boss - Spandam", AOKIJI, 'Cave Isle Mid Boss - "Fire Fist" Portgas D. Ace',
                     BLACKBEARD]
SECRET_BOSSES = ["Wooded Isle Secret Boss - Buggy the Clown", "Gorge Isle Secret Boss - Nightmare Luffy",
                 "Iceberg Isle Secret Boss - Rampaging Chopper", "Cave Isle Secret Boss - Evil Guardian"]


def final_door_bosses(mode: int) -> List[str]:
    return (MID_ISLAND_BOSSES if mode >= 1 else []) + (SECRET_BOSSES if mode >= 2 else [])

# Crafting first-time checks: (room, row, original result name, art level, dummy?)
# Art level = row // 8 (rows 0-7 level 0 ... 24-31 level 3, confirmed in game).
# dummy=True: the result is a one-time key item and is replaced for good by "Archipelago Item".
CRAFTS: List[Tuple[str, int, str, bool]] = [
    ("workshop", 1, "Bug-Catcher Net", False), ("workshop", 2, "Fishing Rod", True),
    ("workshop", 3, "Clima-Tact Repair", True), ("workshop", 4, "Kuwagata", False),
    ("workshop", 6, "Fishing Rod Upgrade", True), ("workshop", 7, "Fishing Line Upgrade", True),
    ("workshop", 9, "Power Vacuum Cleaner", True), ("workshop", 10, "Whopper Fishing Rod", True),
    ("workshop", 11, "Palette Upgrade 1", True), ("workshop", 12, "Jet Dial", True),
    ("workshop", 13, "Impact Dial", True), ("workshop", 14, "Whopper Rod Upgrade", True),
    ("workshop", 19, "Palette Upgrade 2", True), ("workshop", 20, "Heavy Nunchaku", True),
    ("workshop", 21, "Bombs", False), ("workshop", 23, "Special Item Bag", True),
    ("workshop", 27, "Steel Violin Strings", True),
    ("kitchen", 7, "Broiled Killifish", False), ("kitchen", 12, "Simmered Ecrevisse", False),
    ("pharmacy", 0, "Healing Capsule", False), ("pharmacy", 8, "Healing Tonic", False),
    ("pharmacy", 26, "Poison Ball", False),
]
# Every recipe in the game whose result is a one-time key item (kept as the dummy for good,
# including ones not reachable in this test).
DUMMY_RECIPES: Dict[str, List[int]] = {
    "workshop": [2, 3, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 19, 20, 23, 24, 26, 27, 28, 30],
    "pharmacy": [14, 28],
}
ROOM_LOCATION_PREFIX = {"workshop": "Usopp's Workshop - Craft", "kitchen": "Sanji's Kitchen - Cook",
                        "pharmacy": "Chopper's Pharmacy - Compound"}
ROOM_ITEM = {"workshop": "Usopp's Workshop", "kitchen": "Sanji's Kitchen", "pharmacy": "Chopper's Pharmacy",
             "franky": "Franky's Supplies"}
# Crafting options: room -> (unlock option, "required for art" option, character index). "franky" = Franky's Supplies
# (dev2, 0.30.0; only with the franky_supplies option).
ROOM_OPTIONS = {"workshop": ("workshop_unlock", "usopp_required_for_art", 2),
                "kitchen": ("kitchen_unlock", "sanji_required_for_art", 3),
                "pharmacy": ("pharmacy_unlock", "chopper_required_for_art", 5),
                "franky": ("franky_supplies_unlock", "franky_required_for_art", 7)}
ROOM_ART = {"workshop": "Usopp - Progressive Art of Development", "kitchen": "Sanji - Progressive Art of Cooking",
            "pharmacy": "Chopper - Progressive Art of Compounding", "franky": "Franky - Progressive Art of Supplying"}
for _room, _row, _res, _d in CRAFTS:
    _loc(f"{ROOM_LOCATION_PREFIX[_room]} {_res}", "Thousand Sunny", ("craft", _room, _row))

# Fishing / creature catching: first catch of each = a location (the item's "ever obtained" bit).
# Item ids from the game's item table; all 20 of each get location ids so seeds stay compatible when
# more islands are added. Only the ones catchable in this world's scope (rules.SOURCES) can be chosen.
CREATURES: Dict[int, str] = {
    97: "Seagull", 98: "Tempest Mouse", 99: "Invisible Swallowtail", 100: "Swallowtail Butterfly",
    101: "Honey Bee", 102: "Tree Frog", 103: "Doctor Hornet", 104: "Lightning Beetle", 105: "Flying Penguin",
    106: "Hercules Beetle", 107: "Golden Hercules", 108: "Rock Lizard", 109: "Mammoth Toad", 110: "Mole",
    111: "Icicle Lizard", 112: "Ice Beetle", 113: "Sleep Butterfly", 114: "Fire Hercules",
    115: "Light Bulb Firefly", 116: "Lantern Trilobite",
}
FISH: Dict[int, str] = {
    117: "Clawed Shrimp", 118: "Treasure Shell", 119: "Striped Clam", 120: "Superstar Starfish",
    121: "Fist Crayfish", 122: "Forked-Tail Killifish", 123: "Smiley Jellyfish", 124: "Oriental Butterflyfish",
    125: "Shining Saury", 126: "Salamandrake", 127: "Balloon Catfish", 128: "Adventure Fish", 129: "Ice Sunfish",
    130: "Skull Knight", 131: "Elephant Tuna", 132: "Shark", 133: "Panda Shark", 134: "Large Sea King",
    135: "Extra-Large Sea King", 136: "Giant Turtle Sea King",
}
for _gid, _n in FISH.items():
    _loc(f"Fishing - {_n}", "Wooded Isle Part 1", ("catch", _gid))
for _gid, _n in CREATURES.items():
    _loc(f"Creatures - {_n}", "Wooded Isle Part 1", ("catch", _gid))

# Co-op move level-up locations (levels 2-5), added after the fish / creatures so earlier IDs keep their numbers.
# (move name, co-op number, unlock item, members). Level: byte at Z + 0x568 + co-op * 2 of each member
# (Hammer Comet = co-op 3 at Z + 0x56E in both Usopp and Chopper, user 2026-10-19). Members come from the
# game's co-op definition masks (opuc-coop-moves.md). They count as supers for the importance options.
COOP_LOCATIONS: List[Tuple[str, int, str, Tuple[str, ...]]] = [
    ("Gum Gum 300 Pound Cannon", 2, "Gum Gum 300 Pound Cannon", ("Luffy", "Zoro")),
    ("Uso/Cho Hammer Comet", 3, "Uso/Cho Hammer Comet", ("Usopp", "Chopper")),
    ("Lightning Bone Sword", 1, "Certificate", ("Usopp", "Nami", "Robin", "Brook")),
]
COOP_MEMBERS: Dict[int, Tuple[int, ...]] = {cid: tuple(CHAR_INDEX[c] for c in who) for _m, cid, _i, who in COOP_LOCATIONS}
for _m, _cid, _item, _who in COOP_LOCATIONS:
    for _lv in MOVE_LEVELS:
        _loc(f"Co-op - {_m} Level {_lv}", "Wooded Isle Part 1", ("coop", _cid, _lv))

# Story progress in the Prologue (unskippable; Part 3 Completed comes after Shrine 1). Added last so earlier
# location IDs keep their numbers.
_loc("Prologue Part 1 Completed", "Prologue Part 1", ("flag", 11011))
_loc("Prologue Part 2 Completed", "Prologue Part 2", ("flag", 11021))
_loc("Meet Gabri", "Prologue Part 3", ("flag", 11032))
_loc("Prologue Part 3 Completed", "Prologue Part 3", ("flag", 11031))

# ---- Island 2 update (0.16.0). Everything here is after Eneru, so these only exist with goal Gorge Isle.
# Eneru is a location once he isn't the goal; his Gabri level-up, two Sunny chests and Lightning Beetles
# (Wooded Isle Part 2, outside the boss room) come after him (user, 2026-10-22).
_loc(ENERU, "Island Boss", ("flag", 11351))
_loc("Wooded Isle - Gabri Level Up Event 2", "Post-Eneru", ("flag", 11353))
_loc("Thousand Sunny - Pickaxe Chest", "Thousand Sunny (After an Island Boss)", ("chest", 10857))
_loc("Thousand Sunny - Red Fruit Chest", "Thousand Sunny (After an Island Boss)", ("chest", 10850))
# Gorge Isle (Island 2), user's region map 2026-10-22. Obstructed Paths / Hidden Area / Secret Boss need a Mole
# (not in logic yet): no locations there.
_loc("First Step on the Gorge Isle", "Gorge Isle Part 1", ("flag", 12200))
_loc("Gorge Isle - Zombie Ambush", "Gorge Isle Part 1", ("flag", 12251))
_loc("Gorge Isle - Golden Fruit Chest", "Gorge Isle Part 2", ("chest", 12700))
_loc("Gorge Isle Shrine - The Silent Ancient Creature", "Gorge Isle Part 2", ("shrine", 200))
_loc("Gorge Isle Mid Boss - Captain Kuro", "Gorge Isle Part 3", ("flag", 12301))
_loc("Gorge Isle Mid Boss - Don Krieg", "Gorge Isle Part 3", ("flag", 12302))
_loc("Gorge Isle - Gabri Level Up Event 1", "Gorge Isle Part 3", ("flag", 12303))
_loc("Gorge Isle - Marine Ambush", "Gorge Isle Part 3", ("flag", 12271))
_loc("Gorge Isle - Red Orb Chest", "Gorge Isle Part 3", ("chest", 12705))
_loc("Gorge Isle - Blue Fruit Chest", "Gorge Isle Part 3", ("chest", 12706))
_loc("Gorge Isle Build Site - An Incomplete Path", "Gorge Isle Part 3", ("shrine", 211))
_loc("Gorge Isle - Antidote Powder Chest", "Gorge Isle Part 4", ("chest", 12701))
_loc("Gorge Isle - Royal Jelly Chest", "Gorge Isle Part 4", ("chest", 12703))
_loc("Gorge Isle - Enhanced Reel Chest", "Gorge Isle Part 4", ("chest", 12704))
_loc('Gorge Isle Monument - "Creation"', "Gorge Isle Part 4", ("flag", 12652))
_loc("Gorge Isle Shrine - The Ruins in the Sunset", "Gorge Isle Part 4", ("shrine", 201))
_loc("Gorge Isle Build Site - An Incomplete Path (2)", "Gorge Isle Part 4", ("shrine", 212))
_loc("Gorge Isle Build Site - An Unclimbable Path", "Gorge Isle Optional Bridge Path", ("shrine", 213))
_loc("Gorge Isle - Mask Fragment Chest", "Gorge Isle Optional Ladder Path", ("chest", 12702))
_loc("Gorge Isle Build Site - An Incomplete Path (3)", "Gorge Isle Optional Ladder Path", ("shrine", 214))
_loc("Gorge Isle - Large Marine Ambush", "Gorge Isle Optional Poison Path", ("flag", 12263))
_loc('Gorge Isle Monument - "Hope"', "Gorge Isle Optional Poison Path", ("flag", 12651))
# ---- 0.17.0: islands open with Log Pose items; the final island (Central Isle) and after-Gecko Moria checks.
_loc("Thousand Sunny - Gold Orb Chest (1)", "Post-Eneru", ("chest", 10852))          # switched on by 11353
_loc(MORIA, "Gorge Isle Island Boss", ("flag", 12351))
_loc("Gorge Isle - Gabri Level Up Event 2", "Post-Gecko Moria", ("flag", 12353))
_loc("Thousand Sunny - Gold Orb Chest (2)", "Post-Gecko Moria", ("chest", 10853))   # switched on by 12353
_loc('Central Isle Monument - "Inferno"', "Central Isle", ("flag", 15800))
# Sunny shrine 1010, build site on Wooded Isle once Gorge Isle has been reached (user, 2026-10-22)
_loc("Thousand Sunny - Wherever Cannon", "Gorge Isle Part 1", ("shrine", 1010))

# Recipes that only became possible with Gorge Isle ingredients (or weren't listed before). Locations are
# only created for recipes whose ingredients are all reachable in the seed (rules.craft_in_scope).
CRAFTS_EXTRA: List[Tuple[str, int, str, bool]] = [
    ("workshop", 5, "Traps", False), ("workshop", 8, 'Giant Slingshot "Kabuto"', True),
    ("workshop", 15, "Large Item Bag", True), ("workshop", 17, "Batteries", False),
    ("workshop", 24, "Sogeking Mask", True), ("workshop", 25, "Flamethrowers", False),
    ("workshop", 26, "Sea King Fishing Rod", True), ("workshop", 28, "Uso/Cho Hammer Comet", True),
    ("workshop", 30, "Sea King Rod Upgrade", True),
    ("kitchen", 0, "Angel Omelette", False), ("kitchen", 2, "Large Mushroom Salad", False),
    ("kitchen", 6, "Seagull Bone Soup", False), ("kitchen", 8, "Shrimp with Tartar Sauce", False),
    ("kitchen", 10, "Mock Cherry Pie", False), ("kitchen", 13, "Saury Full Course", False),
    ("kitchen", 14, "Pirate Shaved Ice", False), ("kitchen", 15, "Pirate's Lunch", False),
    ("kitchen", 16, "Sauteed Tuna Steak", False), ("kitchen", 18, "Special Pirate Soda", False),
    ("kitchen", 19, "Baked Stone Stew", False), ("kitchen", 20, "Spicy Miso Shark's Fin", False),
    ("kitchen", 22, "Octopus Dumplings", False), ("kitchen", 23, "Ancient-Recipe Soup", False),
    ("kitchen", 24, "Sashimi Assortment", False), ("kitchen", 26, "Stamina Stew", False),
    ("kitchen", 28, "Giant Shell Boat", False), ("kitchen", 29, "Roasted Meat Festival", False),
    ("kitchen", 30, "Meat-Lover's Delight", False),
    ("pharmacy", 2, "Stamina Capsule", False), ("pharmacy", 5, "Dual-Action Capsule", False),
    ("pharmacy", 7, "Gunpowder", False), ("pharmacy", 10, "Stamina Tonic", False),
    ("pharmacy", 12, "Syrup", False), ("pharmacy", 13, "Dual-Action Tonic", False),
    ("pharmacy", 14, "Experiment Equipment", True), ("pharmacy", 15, "Thunder Powder", False),
    ("pharmacy", 17, "Anti-Cold Cream", False), ("pharmacy", 18, "Antidote Powder", False),
    ("pharmacy", 23, "Ice Powder", False), ("pharmacy", 25, "Restorative Drug", False),
    ("pharmacy", 28, "Rumble Ball", True), ("pharmacy", 31, "Flame Powder", False),
]
for _room, _row, _res, _d in CRAFTS_EXTRA:
    _loc(f"{ROOM_LOCATION_PREFIX[_room]} {_res}", "Thousand Sunny", ("craft", _room, _row))
CRAFTS += CRAFTS_EXTRA

# ---- Island 3 update (0.21.0): Iceberg Isle (docs/island3_scope.md, user's notes 2026-10-28). Obstructed Paths
# (Mole) aren't in logic: monuments 13651 / 13652, ambush 13281, secret boss 13401 / 13403, chests 13702 / 13705.
_loc("First Step on the Iceberg Isle", "Iceberg Isle Part 1", ("flag", 13200))
_loc("Iceberg Isle - Pirate Ambush", "Iceberg Isle Part 1", ("flag", 13251))
_loc("Iceberg Isle Build Site - An Unclimbable Path", "Iceberg Isle Part 1", ("shrine", 311))
_loc("Iceberg Isle - Large Mud Puppet Ambush", "Iceberg Isle Part 2", ("flag", 13263))
_loc("Iceberg Isle Shrine - The Cliff of Ice", "Iceberg Isle Part 2", ("shrine", 300))
_loc('Iceberg Isle Mid Boss - "Tin-Plate" Wapol', "Iceberg Isle Part 4", ("flag", 13301))
_loc("Iceberg Isle - Gabri Level Up Event 1", "Iceberg Isle Part 4", ("flag", 13303))
_loc("Iceberg Isle - White Orb Chest", "Iceberg Isle Part 4", ("chest", 13704))      # switched on by 13303
_loc("Iceberg Isle - Frozen Meat Chest", "Iceberg Isle Part 4", ("chest", 13703))
_loc("Iceberg Isle Build Site - An Unclimbable Path (2)", "Iceberg Isle Part 4", ("shrine", 312))
_loc("Iceberg Isle - Vision Dial Chest", "Iceberg Isle Optional Ladder Route", ("chest", 13700))   # Map 3
_loc("Iceberg Isle - Mystery Gadget Chest", "Iceberg Isle Optional Ladder Route", ("chest", 13706))
_loc("Iceberg Isle - Marine Ambush", "Iceberg Isle Part 5", ("flag", 13271))
_loc("Iceberg Isle Shrine - The Hall of Blizzards", "Iceberg Isle Part 5", ("shrine", 301))
_loc("Iceberg Isle - Gourmet Mushroom Chest", "Iceberg Isle Part 6", ("chest", 13701))
_loc("Iceberg Isle Island Boss - Spandam", "Iceberg Isle Island Boss", ("flag", 13352))
# 13353 starts the Aokiji fight after Spandam; its cutscene is a Gabri level-up (user: a location)
_loc("Iceberg Isle - Gabri Level Up Event 2", "Iceberg Isle Island Boss", ("flag", 13353))
_loc(AOKIJI, "Iceberg Isle Island Boss", ("flag", 13355))
_loc("Iceberg Isle - Gabri Level Up Event 3", "Post-Aokiji", ("flag", 13356))
_loc("Thousand Sunny - Gold Orb Chest (3)", "Post-Aokiji", ("chest", 10854))         # switched on by 13356
_loc("Thousand Sunny - Restorative Drug Chest", "Post-Aokiji", ("chest", 10855))     # switched on by 13356
_loc("First Step on the Central Isle", "Central Isle", ("flag", 15200))

# ---- Island 4 update (0.27.0): Cave Isle (user's notes 2026-11-06), plus every island's Obstructed Paths (Moles from
# Cave Isle Part 2 make them possible). Added last so earlier location ids stay.
_loc("First Step on the Cave Isle", "Cave Isle Part 1", ("flag", 14200))
_loc("Cave Isle - Déjà Vu?", "Cave Isle Part 2", ("flag", 14201))
_loc("Cave Isle - Large Agent Ambush", "Cave Isle Part 2", ("flag", 14253))
_loc("Cave Isle - World Government Ambush", "Cave Isle Part 2", ("flag", 14271))
_loc("Cave Isle - Cramped Cave Ambush", "Cave Isle Part 2", ("flag", 14261))
_loc("Cave Isle - Guardian Ambush", "Cave Isle Poison Route", ("flag", 14281))
_loc("Cave Isle Shrine - The Burning Cavity", "Cave Isle Part 2", ("shrine", 400))
_loc("Cave Isle Shrine - The Abyss", "Cave Isle Part 2", ("shrine", 401))
_loc("Cave Isle Build Site - An Obstructed Path", "Cave Isle Part 2", ("shrine", 411))
_loc("Cave Isle Build Site - An Incomplete Path", "Cave Isle Part 2", ("shrine", 412))
_loc('Cave Isle Monument - "Drifting Away"', "Cave Isle Part 2", ("flag", 14651))
_loc('Cave Isle Monument - "A Certain Island"', "Cave Isle Part 2", ("flag", 14652))
_loc("Cave Isle - Healing Tonic Chest", "Cave Isle Poison Route", ("chest", 14700))
_loc("Cave Isle - Tone Dial Chest", "Cave Isle Water Route", ("chest", 14701))        # Map 7
_loc("Cave Isle - Stamina Tonic Chest", "Cave Isle Part 2", ("chest", 14702))
_loc("Cave Isle - Pure Iron Ore Chest", "Cave Isle Part 2", ("chest", 14703))         # Map 5
_loc('Cave Isle Mid Boss - "Fire Fist" Portgas D. Ace', "Cave Isle Mid Boss Room", ("flag", 14301))
_loc("Cave Isle - Gabri Level Up Event 1", "Cave Isle Mid Boss Room", ("flag", 14303))
_loc("Cave Isle - Black Orb Chest", "Cave Isle Mid Boss Room", ("chest", 14704))    # switched on by 14303
_loc(BLACKBEARD, "Cave Isle Island Boss", ("flag", 14351))
_loc("Cave Isle - Gabri Level Up Event 2", "Post-Blackbeard", ("flag", 14353))
_loc("Thousand Sunny - Revival Elixir Chest", "Post-Blackbeard", ("chest", 10856))     # switched on by 14353
_loc("Cave Isle Secret Boss - Evil Guardian", "Cave Isle Secret Boss Room", ("flag", 14401))
_loc("Cave Isle - Gabri Level Up Event 3", "Cave Isle Secret Boss Room", ("flag", 14403))
_loc("Cave Isle - Sea King Head Crest Chest", "Cave Isle Secret Boss Room", ("chest", 14705))   # switched on by 14403
# Wooded Isle: Obstructed Paths 1 and 2 (Build Sites 3 / 4, both in Part 1) lead to the Hidden Beach
_loc("Wooded Isle Build Site - An Obstructed Path", "Wooded Isle Part 1", ("shrine", 113))
_loc("Wooded Isle Build Site - An Obstructed Path (2)", "Wooded Isle Part 1", ("shrine", 114))
_loc('Wooded Isle Monument - "Seal"', "Wooded Isle Hidden Beach", ("flag", 11653))
_loc("Wooded Isle - Ultimate Reel Chest", "Wooded Isle Hidden Beach", ("chest", 11703))  # Map 10
# Gorge Isle: Obstructed Path 1 (Build Site 5, Part 1) -> Hidden Area (Brown Fruit); Obstructed Path 2 (Build Site 6,
# Poison Path) -> Secret Boss Area
_loc("Gorge Isle Build Site - An Obstructed Path", "Gorge Isle Part 1", ("shrine", 215))
_loc("Gorge Isle Build Site - An Obstructed Path (2)", "Gorge Isle Optional Poison Path", ("shrine", 216))
_loc("Gorge Isle Secret Boss - Nightmare Luffy", "Gorge Isle Secret Boss Area", ("flag", 12401))
_loc("Gorge Isle - Gabri Level Up Event 3", "Gorge Isle Secret Boss Area", ("flag", 12403))
_loc("Gorge Isle - Sea King Shell Chest", "Gorge Isle Secret Boss Area", ("chest", 12707))   # switched on by 12403
# Iceberg Isle: Obstructed Path 1 (Build Site 3, Part 2), Obstructed Path 2 (Build Site 4, Ladder Route)
_loc("Iceberg Isle Build Site - An Obstructed Path", "Iceberg Isle Part 2", ("shrine", 313))
_loc("Iceberg Isle Build Site - An Obstructed Path (2)", "Iceberg Isle Optional Ladder Route", ("shrine", 314))
_loc("Iceberg Isle - Revival Elixir Chest", "Iceberg Isle Obstructed Path", ("chest", 13702))   # Map 9
_loc('Iceberg Isle Monument - "Reward"', "Iceberg Isle Obstructed Path", ("flag", 13652))
_loc("Iceberg Isle - Enforcer Ambush", "Iceberg Isle Obstructed Path (2)", ("flag", 13281))
_loc('Iceberg Isle Monument - "Orbs"', "Iceberg Isle Obstructed Path (2)", ("flag", 13651))
_loc("Iceberg Isle Secret Boss - Rampaging Chopper", "Iceberg Isle Obstructed Path (2)", ("flag", 13401))
_loc("Iceberg Isle - Gabri Level Up Event 4", "Iceberg Isle Obstructed Path (2)", ("flag", 13403))
_loc("Iceberg Isle - Hardtack Ration Chest", "Iceberg Isle Obstructed Path (2)", ("chest", 13705))  # by 13403

# ---- 0.28.0: Materialsanity (option materialsanity): first pickup of each natural material = "Got X", checked by
# the item's "ever obtained" bit. Game item ids from item_src (row numbers). Logic = rules.SOURCES.
MATERIALS: Dict[int, str] = {
    31: "Medicinal Herbs", 32: "Toxin", 34: "Bitter Grass", 36: "Royal Jelly", 37: "Nectar", 38: "Bamboo Sprout",
    39: "Bamboo", 40: "Wood", 42: "Lens", 43: "Rubber Fruit", 44: "Golden Fruit", 45: "Blue Fruit", 46: "Red Fruit",
    47: "Brown Fruit", 48: "Coconut", 49: "Long Vine", 50: "Spider Web", 52: "Mysterious Seaweed",
    53: "Mystery Mushroom", 54: "Gourmet Mushroom", 55: "Wilted Carrot", 56: "Snow Radish", 57: "Marble",
    58: "Frozen Meat", 59: "Flour", 60: "Mysterious Bone", 61: "Clay", 63: "Magnetic Stone", 65: "Dial Fragment",
    66: "Ice Shard", 67: "Volcanic Rock", 68: "Explosive Rock Fragment", 70: "Pure Iron Ore", 71: "Handy Rock",
    72: "Scrap from a Cloak", 73: "Iron Scrap", 74: "Golden Egg", 75: "Mystery Egg", 76: "Sticky Sap", 78: "Ashes",
}   # (Hardtack Ration left out: it stays filler, user 0.29.4. It was the last location, so no other id moved.)
for _gid, _n in MATERIALS.items():
    _loc(f"Got {_n}", "Wooded Isle Part 1", ("material", _gid))

# ---- 0.30.0: Extra Crafting Recipes (option extra_crafting_recipes) and Franky's Supplies (option franky_supplies).
# The empty recipe rows of the three rooms get random recipes (made by the world from each room's material pool,
# user's Extra_Recipes.xlsx) whose result is an Archipelago Item. Franky's Supplies (dev2): 9 fixed trades for real items
# paid in Old Gold Coins, the other 23 rows random recipes from Franky's pool.
EXTRA_SLOTS: Dict[str, List[int]] = {
    "workshop": [0, 16, 18, 22, 29, 31],
    "kitchen": [1, 3, 4, 5, 9, 11, 17, 21, 25, 27, 31],
    "pharmacy": [1, 3, 4, 6, 9, 11, 16, 19, 20, 21, 22, 24, 27, 29, 30],
}
# Franky's fixed trades: row -> (result, ((ingredient, count), ...))
FRANKY_TRADES: Dict[int, Tuple[str, Tuple[Tuple[str, int], ...]]] = {
    0: ("Scrap from a Cloak", (("Old Gold Coin", 1),)), 4: ("Dial Fragment", (("Old Gold Coin", 1),)),
    8: ("Brown Fruit", (("Old Gold Coin", 2),)), 12: ("Mole", (("Old Gold Coin", 2),)),
    16: ("Sticky Sap", (("Old Gold Coin", 3),)), 20: ("Frozen Meat", (("Old Gold Coin", 3),)),
    24: ("Sea King Fin", (("Old Gold Coin", 5), ("Special Pirate Soda", 1))),
    28: ("Sea King Head Crest", (("Old Gold Coin", 5), ("Special Pirate Soda", 1))),
    29: ("Sea King Shell", (("Old Gold Coin", 5), ("Special Pirate Soda", 1))),
}
FRANKY_AP_ROWS: List[int] = [r for r in range(32) if r not in FRANKY_TRADES]
# Rarity weights and how many different ingredients a random recipe asks for (user)
RARITY_WEIGHTS = {"C": 0.45, "U": 0.25, "R": 0.15, "S": 0.08, "V": 0.05, "L": 0.02}
INGREDIENT_COUNT_WEIGHTS = {1: 20, 2: 50, 3: 25, 4: 5}
# Pools: (ingredient, rarity, amount: "1", "1-3" or "10/20/30" = one of those). 0.30.2 (user): every 1-5 is now 1-3;
# Lens, Pure Iron Ore, Mystery Egg, the three Tonics and Magnetic Stone always 1; Restorative Drug left out.
EXTRA_POOLS: Dict[str, List[Tuple[str, str, str]]] = {
    "workshop": [
        ('Bitter Grass', "C", "1-3"), ('Royal Jelly', "C", "1-3"), ('Nectar', "C", "1-3"), 
        ('Bamboo Sprout', "C", "1-3"), ('Bamboo', "C", "1-3"), ('Wood', "C", "1-3"), ('Lens', "C", "1"), 
        ('Rubber Fruit', "C", "1-3"), ('Coconut', "C", "1-3"), ('Long Vine', "C", "1-3"), ('Spider Web', "C", "1-3"), 
        ('Marble', "C", "1-3"), ('Mysterious Bone', "C", "1-3"), ('Clay', "C", "1-3"), ('Ice Shard', "C", "1-3"), 
        ('Volcanic Rock', "C", "1-3"), ('Explosive Rock Fragment', "C", "1-3"), ('Handy Rock', "C", "1-3"), 
        ('Iron Scrap', "C", "1-3"), ('Sticky Sap', "C", "1"), ('Treasure Shell', "L", "1"), 
        ('Sea King Fin', "L", "1"), ('Sea King Head Crest', "L", "1"), ('Sea King Shell', "L", "1"), 
        ('Flame Powder', "R", "10/20/30"), ('Ice Powder', "R", "10/20/30"), ('Thunder Powder', "R", "10/20/30"), 
        ('Syrup', "R", "1"), ('Traps', "R", "1"), ('Magnetic Stone', "R", "1"), ('Pure Iron Ore', "R", "1"), 
        ('Tempest Mouse', "R", "1"), ('Lightning Beetle', "R", "1"), ('Flying Penguin', "R", "1"), 
        ('Lantern Trilobite', "R", "1"), ('Scrap from a Cloak', "S", "1"), ('Skull Knight', "S", "1"), 
        ('Special Pirate Soda', "S", "1"), ('Gunpowder', "U", "10/20/30"), ('Kuwagata', "U", "1"), 
        ('Mysterious Seaweed', "U", "1-3"), ('Dial Fragment', "U", "1-3"), ('Mystery Egg', "U", "1"), 
        ('Ashes', "U", "1-3"), ('Seagull', "U", "1"), ('Tree Frog', "U", "1"), ('Hercules Beetle', "U", "1"), 
        ('Rock Lizard', "U", "1"), ('Icicle Lizard', "U", "1"), ('Ice Beetle', "U", "1"), 
        ('Fire Hercules', "U", "1"), ('Clawed Shrimp', "U", "1"), ('Striped Clam', "U", "1"), 
        ('Fist Crayfish', "U", "1"), ('Adventure Fish', "U", "1"), ('Flamethrowers', "V", "10/20/30"), 
        ('Batteries', "V", "10/20/30"), ('Bombs', "V", "10/20/30"), ('Poison Ball', "V", "10/20/30"), 
        ('Golden Egg', "V", "1"), ('Golden Hercules', "V", "1"), ('Shark', "V", "1"), ('Panda Shark', "V", "1"), 
    ],
    "kitchen": [
        ('Medicinal Herbs', "C", "1-3"), ('Bitter Grass', "C", "1-3"), ('Royal Jelly', "C", "1-3"), 
        ('Nectar', "C", "1-3"), ('Bamboo', "C", "1-3"), ('Rubber Fruit', "C", "1-3"), ('Golden Fruit', "C", "1-3"), 
        ('Blue Fruit', "C", "1-3"), ('Red Fruit', "C", "1-3"), ('Coconut', "C", "1-3"), 
        ('Mystery Mushroom', "C", "1-3"), ('Gourmet Mushroom', "C", "1-3"), ('Wilted Carrot', "C", "1-3"), 
        ('Flour', "C", "1-3"), ('Ice Shard', "C", "1-3"), ('Mystery Egg', "C", "1"), ('Hardtack Ration', "C", "1"), 
        ('Treasure Shell', "L", "1"), ('Sea King Fin', "L", "1"), ('Sea King Head Crest', "L", "1"), 
        ('Sea King Shell', "L", "1"), ('Flame Powder', "R", "10/20/30"), ('Ice Powder', "R", "10/20/30"), 
        ('Healing Tonic', "R", "1"), ('Stamina Tonic', "R", "1"), ('Dual-Action Tonic', "R", "1"), 
        ('Syrup', "R", "1"), ('Brown Fruit', "R", "1-3"), ('Frozen Meat', "R", "1"), ('Mysterious Bone', "R", "1-3"), 
        ('Volcanic Rock', "R", "1-3"), ('Flying Penguin', "R", "1"), ('Ice Sunfish', "R", "1"), 
        ('Skull Knight', "R", "1"), ('Elephant Tuna', "R", "1"), ('Mysterious Seaweed', "U", "1-3"), 
        ('Snow Radish', "U", "1-3"), ('Sticky Sap', "U", "1"), ('Seagull', "U", "1"), ('Tempest Mouse', "U", "1"), 
        ('Honey Bee', "U", "1"), ('Tree Frog', "U", "1"), ('Doctor Hornet', "U", "1"), ('Rock Lizard', "U", "1"), 
        ('Mammoth Toad', "U", "1"), ('Icicle Lizard', "U", "1"), ('Clawed Shrimp', "U", "1"), 
        ('Striped Clam', "U", "1"), ('Fist Crayfish', "U", "1"), ('Forked-Tail Killifish', "U", "1"), 
        ('Smiley Jellyfish', "U", "1"), ('Oriental Butterflyfish', "U", "1"), ('Shining Saury', "U", "1"), 
        ('Balloon Catfish', "U", "1"), ('Adventure Fish', "U", "1"), ('Golden Egg', "V", "1"), 
        ('Superstar Starfish', "V", "1"), ('Salamandrake', "V", "1"), ('Shark', "V", "1"), ('Panda Shark', "V", "1"), 
    ],
    "pharmacy": [
        ('Flamethrowers', "V", "10/20/30"), ('Flame Powder', "S", "10/20/30"), ('Ice Powder', "S", "10/20/30"), 
        ('Thunder Powder', "S", "10/20/30"), ('Gunpowder', "R", "10/20/30"), ('Poison Ball', "S", "10/20/30"), 
        ('Healing Tonic', "R", "1"), ('Healing Capsule', "C", "1-3"), ('Stamina Tonic', "R", "1"), 
        ('Stamina Capsule', "C", "1-3"), ('Dual-Action Tonic', "R", "1"), ('Dual-Action Capsule', "C", "1-3"), 
        ('Antidote Powder', "S", "1"), ('Anti-Cold Cream', "S", "1"), 
        ('Syrup', "R", "1"), ('Medicinal Herbs', "C", "1-3"), ('Toxin', "C", "1-3"), ('Bitter Grass', "C", "1-3"), 
        ('Royal Jelly', "C", "1-3"), ('Nectar', "C", "1-3"), ('Bamboo Sprout', "R", "1-3"), ('Bamboo', "R", "1-3"), 
        ('Wood', "C", "1-3"), ('Lens', "S", "1"), ('Coconut', "C", "1-3"), ('Mysterious Seaweed', "S", "1-3"), 
        ('Mystery Mushroom', "C", "1-3"), ('Gourmet Mushroom', "C", "1-3"), ('Ice Shard', "R", "1-3"), 
        ('Volcanic Rock', "R", "1-3"), ('Explosive Rock Fragment', "S", "1-3"), ('Handy Rock', "R", "1-3"), 
        ('Iron Scrap', "R", "1-3"), ('Mystery Egg', "C", "1"), ('Sticky Sap', "C", "1-3"), ('Ashes', "C", "1-3"), 
        ('Invisible Swallowtail', "R", "1"), ('Swallowtail Butterfly', "R", "1"), ('Honey Bee', "R", "1"), 
        ('Tree Frog', "R", "1"), ('Doctor Hornet', "R", "1"), ('Lightning Beetle', "R", "1"), 
        ('Hercules Beetle', "R", "1"), ('Golden Hercules', "R", "1"), ('Rock Lizard', "R", "1"), 
        ('Mammoth Toad', "R", "1"), ('Icicle Lizard', "R", "1"), ('Ice Beetle', "R", "1"), 
        ('Sleep Butterfly', "R", "1"), ('Fire Hercules', "R", "1"), ('Light Bulb Firefly', "R", "1"), 
        ('Lantern Trilobite', "R", "1"), ('Smiley Jellyfish', "R", "1"), 
    ],
    "franky": [
        ('Flamethrowers', "V", "10/20/30"), ('Flame Powder', "S", "10/20/30"), ('Ice Powder', "S", "10/20/30"), 
        ('Batteries', "V", "10/20/30"), ('Thunder Powder', "S", "10/20/30"), ('Bombs', "S", "10/20/30"), 
        ('Gunpowder', "R", "10/20/30"), ('Poison Ball', "V", "10/20/30"), ('Healing Tonic', "R", "1"), 
        ('Healing Capsule', "U", "1-3"), ('Stamina Tonic', "R", "1"), ('Stamina Capsule', "U", "1-3"), 
        ('Dual-Action Tonic', "R", "1"), ('Dual-Action Capsule', "U", "1-3"), 
        ('Antidote Powder', "S", "1"), ('Anti-Cold Cream', "S", "1"), ('Traps', "V", "1"), ('Kuwagata', "R", "1"), 
        ('Syrup', "R", "1"), ('Medicinal Herbs', "C", "1-3"), ('Toxin', "C", "1-3"), ('Bitter Grass', "C", "1-3"), 
        ('Royal Jelly', "C", "1-3"), ('Nectar', "C", "1-3"), ('Bamboo Sprout', "C", "1-3"), ('Bamboo', "C", "1-3"), 
        ('Wood', "C", "1-3"), ('Lens', "C", "1"), ('Rubber Fruit', "C", "1-3"), ('Golden Fruit', "U", "1-3"), 
        ('Blue Fruit', "C", "1-3"), ('Red Fruit', "C", "1-3"), ('Brown Fruit', "R", "1-3"), ('Coconut', "C", "1-3"), 
        ('Long Vine', "C", "1-3"), ('Spider Web', "C", "1-3"), ('Mysterious Seaweed', "R", "1-3"), 
        ('Mystery Mushroom', "C", "1-3"), ('Gourmet Mushroom', "C", "1-3"), ('Wilted Carrot', "C", "1-3"), 
        ('Snow Radish', "C", "1-3"), ('Marble', "C", "1-3"), ('Frozen Meat', "S", "1-3"), ('Flour', "C", "1-3"), 
        ('Mysterious Bone', "C", "1-3"), ('Clay', "C", "1-3"), ('Magnetic Stone', "S", "1"), 
        ('Dial Fragment', "R", "1-3"), ('Ice Shard', "C", "1-3"), ('Volcanic Rock', "R", "1-3"), 
        ('Explosive Rock Fragment', "S", "1-3"), ('Pure Iron Ore', "V", "1"), ('Handy Rock', "C", "1-3"), 
        ('Scrap from a Cloak', "R", "1-3"), ('Iron Scrap', "C", "1-3"), ('Golden Egg', "V", "1"), 
        ('Mystery Egg', "C", "1"), ('Sticky Sap', "R", "1-3"), ('Ashes', "C", "1-3"), ('Seagull', "S", "1"), 
        ('Tempest Mouse', "V", "1"), ('Invisible Swallowtail', "V", "1"), ('Swallowtail Butterfly', "S", "1"), 
        ('Honey Bee', "S", "1"), ('Tree Frog', "S", "1"), ('Doctor Hornet', "S", "1"), 
        ('Lightning Beetle', "S", "1"), ('Flying Penguin', "V", "1"), ('Hercules Beetle', "S", "1"), 
        ('Golden Hercules', "V", "1"), ('Rock Lizard', "S", "1"), ('Mammoth Toad', "V", "1"), ('Mole', "L", "1"), 
        ('Icicle Lizard', "S", "1"), ('Ice Beetle', "S", "1"), ('Sleep Butterfly', "S", "1"), 
        ('Fire Hercules', "S", "1"), ('Light Bulb Firefly', "S", "1"), ('Lantern Trilobite', "S", "1"), 
        ('Clawed Shrimp', "S", "1"), ('Treasure Shell', "S", "1"), ('Striped Clam', "S", "1"), 
        ('Superstar Starfish', "S", "1"), ('Fist Crayfish', "S", "1"), ('Forked-Tail Killifish', "S", "1"), 
        ('Smiley Jellyfish', "S", "1"), ('Oriental Butterflyfish', "S", "1"), ('Shining Saury', "S", "1"), 
        ('Salamandrake', "V", "1"), ('Balloon Catfish', "S", "1"), ('Adventure Fish', "S", "1"), 
        ('Ice Sunfish', "S", "1"), ('Skull Knight', "S", "1"), ('Elephant Tuna', "V", "1"), ('Shark', "V", "1"), 
        ('Panda Shark', "V", "1"), ('Sea King Fin', "L", "1"), ('Sea King Head Crest', "L", "1"), 
        ('Sea King Shell', "L", "1"), ('Angel Omelette', "V", "1"), ('Broiled Killifish', "V", "1"), 
        ('Large Mushroom Salad', "V", "1"), ('Seagull Bone Soup', "V", "1"), ('Mock Cherry Pie', "V", "1"), 
        ('Simmered Ecrevisse', "V", "1"), ('Pirate Shaved Ice', "V", "1"), ('Shrimp with Tartar Sauce', "V", "1"), 
        ('Stamina Stew', "V", "1"), ("Spicy Miso Shark's Fin", "V", "1"), ('Octopus Dumplings', "V", "1"), 
        ('Ancient-Recipe Soup', "V", "1"), ('Sashimi Assortment', "V", "1"), ("Meat-Lover's Delight", "L", "1"),
        ('Roasted Meat Festival', "L", "1"), ('Giant Shell Boat', "L", "1"), ('Sauteed Tuna Steak', "L", "1"), 
        ('Saury Full Course', "V", "1"), ('Baked Stone Stew', "V", "1"), ('Special Pirate Soda', "R", "1-3"), 
        ("Pirate's Lunch", "V", "1"), ('Hardtack Ration', "V", "1"), 
    ],
}
POOL_ITEM_IDS: Dict[str, int] = {
    'Adventure Fish': 128, 'Ancient-Recipe Soup': 151, 'Angel Omelette': 140, 'Anti-Cold Cream': 26,
    'Antidote Powder': 25, 'Ashes': 78, 'Baked Stone Stew': 158, 'Balloon Catfish': 127, 'Bamboo': 39,
    'Bamboo Sprout': 38, 'Batteries': 12, 'Bitter Grass': 34, 'Blue Fruit': 45, 'Bombs': 14,
    'Broiled Killifish': 141, 'Brown Fruit': 47, 'Clawed Shrimp': 117, 'Clay': 61, 'Coconut': 48,
    'Dial Fragment': 65, 'Doctor Hornet': 103, 'Dual-Action Capsule': 22, 'Dual-Action Tonic': 21,
    'Elephant Tuna': 131, 'Explosive Rock Fragment': 68, 'Fire Hercules': 114, 'Fist Crayfish': 121,
    'Flame Powder': 10, 'Flamethrowers': 9, 'Flour': 59, 'Flying Penguin': 105, 'Forked-Tail Killifish': 122,
    'Frozen Meat': 58, 'Giant Shell Boat': 155, 'Golden Egg': 74, 'Golden Fruit': 44, 'Golden Hercules': 107,
    'Gourmet Mushroom': 54, 'Gunpowder': 15, 'Handy Rock': 71, 'Hardtack Ration': 161, 'Healing Capsule': 18,
    'Healing Tonic': 17, 'Hercules Beetle': 106, 'Honey Bee': 101, 'Ice Beetle': 112, 'Ice Powder': 11,
    'Ice Shard': 66, 'Ice Sunfish': 129, 'Icicle Lizard': 111, 'Invisible Swallowtail': 99, 'Iron Scrap': 73,
    'Kuwagata': 28, 'Lantern Trilobite': 116, 'Large Mushroom Salad': 142, 'Lens': 42, 'Light Bulb Firefly': 115,
    'Lightning Beetle': 104, 'Long Vine': 49, 'Magnetic Stone': 63, 'Mammoth Toad': 109, 'Marble': 57,
    "Meat-Lover's Delight": 153, 'Medicinal Herbs': 31, 'Mock Cherry Pie': 144, 'Mole': 110, 'Mysterious Bone': 60,
    'Mysterious Seaweed': 52, 'Mystery Egg': 75, 'Mystery Mushroom': 53, 'Nectar': 37, 'Octopus Dumplings': 150,
    'Old Gold Coin': 79, 'Oriental Butterflyfish': 124, 'Panda Shark': 133, 'Pirate Shaved Ice': 146,
    "Pirate's Lunch": 160, 'Poison Ball': 16, 'Pure Iron Ore': 70, 'Red Fruit': 46, 'Restorative Drug': 24,
    'Roasted Meat Festival': 154, 'Rock Lizard': 108, 'Royal Jelly': 36, 'Rubber Fruit': 43, 'Salamandrake': 126,
    'Sashimi Assortment': 152, 'Saury Full Course': 157, 'Sauteed Tuna Steak': 156, 'Scrap from a Cloak': 72,
    'Sea King Fin': 137, 'Sea King Head Crest': 138, 'Sea King Shell': 139, 'Seagull': 97, 'Seagull Bone Soup': 143,
    'Shark': 132, 'Shining Saury': 125, 'Shrimp with Tartar Sauce': 147, 'Simmered Ecrevisse': 145,
    'Skull Knight': 130, 'Sleep Butterfly': 113, 'Smiley Jellyfish': 123, 'Snow Radish': 56,
    'Special Pirate Soda': 159, "Spicy Miso Shark's Fin": 149, 'Spider Web': 50, 'Stamina Capsule': 20,
    'Stamina Stew': 148, 'Stamina Tonic': 19, 'Sticky Sap': 76, 'Striped Clam': 119, 'Superstar Starfish': 120,
    'Swallowtail Butterfly': 100, 'Syrup': 30, 'Tempest Mouse': 98, 'Thunder Powder': 13, 'Toxin': 32, 'Traps': 27,
    'Treasure Shell': 118, 'Tree Frog': 102, 'Volcanic Rock': 67, 'Wilted Carrot': 55, 'Wood': 40,
}


for _room, _rows in EXTRA_SLOTS.items():
    for _k, _row in enumerate(_rows):
        _loc(f"{ROOM_ITEM[_room]} - Extra Recipe #{_k + 1}", "Thousand Sunny", ("craft", _room, _row))
for _row, (_res, _ing) in FRANKY_TRADES.items():
    _loc(f"Franky's Supplies - {_res} Trade", "Thousand Sunny", ("craft", "franky", _row))
for _k, _row in enumerate(FRANKY_AP_ROWS):
    _loc(f"Franky's Supplies - Archipelago Trade #{_k + 1}", "Thousand Sunny", ("craft", "franky", _row))
EXTRA_RECIPE_LOCATIONS: Dict[Tuple[str, int], str] = {
    l.check[1:]: l.name for l in LOCATIONS
    if l.check[0] == "craft" and (" - Extra Recipe #" in l.name or l.name.startswith("Franky's Supplies - "))}


def amount_choices(spec: str) -> List[int]:
    if "/" in spec:
        return [int(x) for x in spec.split("/")]
    if "-" in spec:
        lo, hi = spec.split("-")
        return list(range(int(lo), int(hi) + 1))
    return [int(spec)]


LOCATION_TABLE: Dict[str, LocDef] = {l.name: l for l in LOCATIONS}
LOCATION_IDS: Dict[str, int] = {l.name: BASE_ID + n for n, l in enumerate(LOCATIONS)}


# ----------------------------------------------------------------------------------------------
# Fishing rod upgrades (option rod_upgrade_items: 30, 6 or 4 copies each of Rod Level / Rod Line)
# ----------------------------------------------------------------------------------------------
ROD_GRADE_BYTES_4 = [0x0A, 0x0B, 0x16, 0x20]     # Fishing Rod max -> Whopper -> Sea King -> MAX
LINE_LEVELS_4 = [8, 16, 23, 30]


def rod_level_from_items(mode: int, k: int) -> int:
    """Rod level (0-30, before the grade-boundary skip) after k Rod Level items."""
    if mode == 6:
        return min(30, 5 * k)
    return min(30, k)


def line_level(mode: int, k: int) -> int:
    """Line level (0-30) after k Rod Line items."""
    if k <= 0:
        return 0
    if mode == 4:
        return LINE_LEVELS_4[min(k, 4) - 1]
    if mode == 6:
        return min(30, 5 * k)
    return min(30, k)


def rod_byte(upgrades: int) -> int:
    """The in-game rod level byte after this many rod upgrades (30 / 6 modes; game_state.rod_level_byte): the grade
    boundaries are skipped, so 10 upgrades = 11 = Whopper, 20 upgrades = 22 = Sea King."""
    n = max(0, min(30, upgrades))
    return n if n < 10 else n + 1 if n < 20 else n + 2


def rod_items_needed(mode: int, level: int) -> int:
    """Rod Level items needed to reach a rod level byte (0-32: 11 = Whopper, 22 = Sea King; a level below 10 = that
    many upgrades = in-game rod Lv level + 1). 4 mode: Fishing Rod max (10) -> Whopper (11) -> Sea King (22) -> MAX.
    1.0.8: the 30 / 6 modes compare the byte too (before, rod level 11 / 22 asked for 11 / 22 upgrades although the
    Whopper / Sea King rod comes at 10 / 20)."""
    if mode == 4:
        return next(k for k, b in enumerate([0] + ROD_GRADE_BYTES_4) if b >= level)
    k = 0
    while k < 30 and rod_byte(rod_level_from_items(mode, k)) < level:
        k += 1
    return k


def line_items_needed(mode: int, level: int) -> int:
    k = 0
    while line_level(mode, k) < level:
        k += 1
    return k


# Super moves (their level-up locations follow the super_move_locations_important option)
SUPER_MOVES = {
    ("Luffy", "Gum Gum Storm"), ("Zoro", "Triple Sword Succession 3000 Worlds"),
    ("Zoro", "Deadly 9 Swords Ashura Ichibugin"), ("Usopp", "Pachinko Chaos"), ("Sanji", "Veau Shot"),
    ("Nami", "Thunderbolt Tempo"), ("Nami", "White Rocking Horse 1"), ("Chopper", "Experiment"),
    ("Robin", "Infinite Fleur Amaryllis"), ("Robin", "Cien Fleur Big Tree"), ("Franky", "Ultimate Hammer"),
    ("Franky", "Heavy Nunchaku"), ("Brook", "Three Verse Arrow Notch Slice"), ("Brook", "Lullaby Parry"),
}

# Locations removed by Super Move Locations: off (super moves and co-op moves)
SUPER_LOCATION_NAMES = ({f"{_c} - {_m} Level {_lv}" for _c, _m in SUPER_MOVES for _lv in MOVE_LEVELS}
                        | {f"Co-op - {_m} Level {_lv}" for _m, _cid, _i, _w in COOP_LOCATIONS for _lv in MOVE_LEVELS})

# Starting Costumes (user, 2026-10-26): option value -> (costume +0xC0, style +0xEC). Costume 0 = Unlimited,
# 1 = Thriller Bark. Luffy's and Usopp's Thriller Bark style 0 is the hat ON. Luffy's options name the hat-off style
# "Thriller Bark"; Usopp's keep the game's default (hat on) as "Thriller Bark" with "Hat Off" as the variant (user).
COSTUME_CHOICES: List[Tuple[str, List[Tuple[str, str, int, int]]]] = [
    ("Luffy", [("unlimited", "Unlimited", 0, 0), ("unlimited_hat_on", "Unlimited (Hat On)", 0, 1),
               ("thriller_bark", "Thriller Bark", 1, 1), ("thriller_bark_hat_on", "Thriller Bark (Hat On)", 1, 0)]),
    ("Zoro", [("unlimited", "Unlimited", 0, 0), ("unlimited_bandana_on", "Unlimited (Bandana On)", 0, 1),
              ("thriller_bark", "Thriller Bark", 1, 0), ("thriller_bark_bandana_on", "Thriller Bark (Bandana On)", 1, 1)]),
    ("Usopp", [("unlimited", "Unlimited", 0, 0), ("unlimited_goggles_on", "Unlimited (Goggles On)", 0, 1),
               ("thriller_bark", "Thriller Bark", 1, 0), ("thriller_bark_hat_off", "Thriller Bark (Hat Off)", 1, 1)]),
    ("Sanji", [("unlimited", "Unlimited", 0, 0), ("unlimited_glasses_on", "Unlimited (Glasses On)", 0, 1),
               ("thriller_bark", "Thriller Bark", 1, 0), ("thriller_bark_glasses_on", "Thriller Bark (Glasses On)", 1, 1)]),
    ("Nami", [("unlimited", "Unlimited", 0, 0), ("unlimited_hair_down", "Unlimited (Hair Down)", 0, 1),
              ("thriller_bark", "Thriller Bark", 1, 0), ("thriller_bark_hair_down", "Thriller Bark (Hair Down)", 1, 1)]),
    ("Chopper", [("unlimited", "Unlimited", 0, 0), ("thriller_bark", "Thriller Bark", 1, 0)]),
    ("Robin", [("unlimited", "Unlimited", 0, 0), ("unlimited_hat_on", "Unlimited (Hat On)", 0, 1),
               ("thriller_bark", "Thriller Bark", 1, 0)]),
    ("Franky", [("unlimited", "Unlimited", 0, 0), ("unlimited_shades_on", "Unlimited (Shades On)", 0, 1),
                ("thriller_bark", "Thriller Bark", 1, 0), ("thriller_bark_shades_on", "Thriller Bark (Shades On)", 1, 1)]),
    ("Brook", [("unlimited", "Unlimited", 0, 0), ("thriller_bark", "Thriller Bark", 1, 0)]),
]
