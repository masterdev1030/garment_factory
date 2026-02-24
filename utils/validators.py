import re
from config.settings import SIZES


def validate_po_number(po):
    if not po or len(po) < 3:
        return False, "PO number too short"
    return True, ""


def validate_size(size):
    if size.upper() not in [s.upper() for s in SIZES]:
        return False, f"Invalid size '{size}'. Must be one of: {', '.join(SIZES)}"
    return True, ""


def validate_color_code(code):
    if not re.match(r'^[A-Z0-9]{2,10}$', code):
        return False, "Color code must be 2-10 alphanumeric uppercase chars"
    return True, ""


def validate_fabric_width(width):
    if width < 30 or width > 120:
        return False, f"Fabric width {width} out of range (30-120 inches)"
    return True, ""


def validate_gsm(gsm):
    if gsm < 50 or gsm > 600:
        return False, f"GSM {gsm} out of range (50-600)"
    return True, ""


def validate_smv(smv):
    if smv <= 0 or smv > 60:
        return False, f"SMV {smv} out of range"
    return True, ""


def validate_qty(qty):
    if not isinstance(qty, int) or qty < 0:
        return False, "Quantity must be a non-negative integer"
    return True, ""
