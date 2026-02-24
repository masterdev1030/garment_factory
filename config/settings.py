import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"

FACTORY_NAME = "Sunrise Garments Ltd."
FACTORY_CODE = "SGL"

DEFAULT_CURRENCY = "USD"
DEFAULT_AQL_LEVEL = "2.5"
DEFAULT_INSPECTION_LEVEL = "II"

MEASUREMENT_TOLERANCE = 0.375  # inches, 3/8"
MAX_MARKER_WIDTH = 60  # inches

SIZES = ["XS", "S", "M", "L", "XL", "2XL", "3XL"]

OPERATOR_COST_PER_MINUTE = 0.08
OVERHEAD_PERCENTAGE = 15

os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)
