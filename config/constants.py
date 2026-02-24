# AQL sampling tables (simplified from ANSI/ASQ Z1.4)
# lot_size_range -> (sample_for_level_I, level_II, level_III)
AQL_SAMPLE_SIZES = {
    (2, 8): (2, 3, 5),
    (9, 15): (2, 5, 8),
    (16, 25): (3, 8, 13),
    (26, 50): (5, 13, 20),
    (51, 90): (5, 13, 20),
    (91, 150): (8, 20, 32),
    (151, 280): (13, 32, 50),
    (281, 500): (20, 50, 80),
    (501, 1200): (32, 80, 125),
    (1201, 3200): (50, 125, 200),
    (3201, 10000): (80, 200, 315),
    (10001, 35000): (125, 315, 500),
    (35001, 150000): (200, 500, 800),
    (150001, 500000): (315, 800, 1250),
}

# accept/reject by sample size and AQL level
AQL_ACCEPT_REJECT = {
    2: {"1.0": (0, 1), "1.5": (0, 1), "2.5": (0, 1), "4.0": (0, 1)},
    3: {"1.0": (0, 1), "1.5": (0, 1), "2.5": (0, 1), "4.0": (0, 1)},
    5: {"1.0": (0, 1), "1.5": (0, 1), "2.5": (1, 2), "4.0": (1, 2)},
    8: {"1.0": (0, 1), "1.5": (0, 1), "2.5": (1, 2), "4.0": (2, 3)},
    13: {"1.0": (0, 1), "1.5": (1, 2), "2.5": (2, 3), "4.0": (3, 4)},
    20: {"1.0": (0, 1), "1.5": (1, 2), "2.5": (3, 4), "4.0": (5, 6)},
    32: {"1.0": (1, 2), "1.5": (2, 3), "2.5": (5, 6), "4.0": (7, 8)},
    50: {"1.0": (1, 2), "1.5": (3, 4), "2.5": (7, 8), "4.0": (10, 11)},
    80: {"1.0": (2, 3), "1.5": (5, 6), "2.5": (10, 11), "4.0": (14, 15)},
    125: {"1.0": (3, 4), "1.5": (7, 8), "2.5": (14, 15), "4.0": (21, 22)},
    200: {"1.0": (5, 6), "1.5": (10, 11), "2.5": (21, 22), "4.0": (21, 22)},
    315: {"1.0": (7, 8), "1.5": (14, 15), "2.5": (21, 22), "4.0": (21, 22)},
    500: {"1.0": (10, 11), "1.5": (21, 22), "2.5": (21, 22), "4.0": (21, 22)},
    800: {"1.0": (14, 15), "1.5": (21, 22), "2.5": (21, 22), "4.0": (21, 22)},
    1250: {"1.0": (21, 22), "1.5": (21, 22), "2.5": (21, 22), "4.0": (21, 22)},
}

DEFECT_CODES = {
    "BHS": ("Broken/Hole Stitch", "major"),
    "SKP": ("Skip Stitch", "major"),
    "UNV": ("Uneven Stitch", "minor"),
    "OPN": ("Open Seam", "critical"),
    "PRK": ("Puckering", "minor"),
    "SHA": ("Shading", "major"),
    "STN": ("Stain", "major"),
    "OIL": ("Oil Mark", "major"),
    "NSM": ("Needle Mark", "minor"),
    "PLT": ("Pleat", "minor"),
    "RWM": ("Raw Edge/Margin", "major"),
    "MIS": ("Misaligned", "major"),
    "SZD": ("Size Deviation", "critical"),
    "CLR": ("Color Mismatch", "critical"),
    "LBL": ("Wrong/Missing Label", "critical"),
    "BTN": ("Button Defect", "major"),
    "ZPR": ("Zipper Defect", "major"),
    "HEM": ("Uneven Hem", "minor"),
    "PRS": ("Press Mark", "minor"),
    "FBR": ("Fabric Defect", "major"),
}

SEAM_TYPES = {
    "LSa": "Superimposed (lockstitch)",
    "LSb": "Lapped",
    "SSa": "Flat (safety stitch)",
    "SSb": "French seam",
    "BSa": "Bound seam",
    "EFa": "Edge finish (overlock)",
    "EFb": "Edge finish (blind hem)",
    "OSa": "Ornamental (topstitch)",
}

GARMENT_TYPES = [
    "T-Shirt", "Polo Shirt", "Dress Shirt", "Blouse",
    "Trouser", "Jean", "Short", "Skirt",
    "Jacket", "Hoodie", "Sweatshirt",
    "Dress", "Jumpsuit", "Vest",
    "Underwear", "Sleepwear",
]

WASH_TYPES = [
    "Enzyme Wash", "Stone Wash", "Acid Wash",
    "Bleach Wash", "Garment Dye", "Softener Wash",
    "Silicon Wash", "Normal Wash",
]

FIBER_CONTENT = [
    "100% Cotton", "100% Polyester", "65/35 Poly-Cotton",
    "60/40 Cotton-Poly", "95/5 Cotton-Spandex",
    "100% Viscose", "100% Linen", "80/20 Cotton-Poly",
    "50/50 Cotton-Poly", "97/3 Cotton-Spandex",
]

MEASUREMENT_POINTS = {
    "tops": [
        "chest_1in_below_armhole", "waist_relaxed", "hip",
        "across_shoulder", "sleeve_length", "cb_length",
        "armhole_straight", "neck_width", "front_length",
    ],
    "bottoms": [
        "waist_relaxed", "hip", "thigh_1in_below_crotch",
        "knee", "leg_opening", "inseam", "outseam",
        "front_rise", "back_rise",
    ],
}

CURRENCIES = {"USD": 1.0, "EUR": 0.92, "GBP": 0.79, "BDT": 110.0, "CNY": 7.24}
