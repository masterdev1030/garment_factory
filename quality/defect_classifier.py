from config.constants import DEFECT_CODES


def classify_defect(code):
    if code in DEFECT_CODES:
        return DEFECT_CODES[code][1]
    return "minor"


def get_defect_description(code):
    if code in DEFECT_CODES:
        return DEFECT_CODES[code][0]
    return f"Unknown defect ({code})"


def list_defects_by_category(category):
    return {
        code: desc
        for code, (desc, cat) in DEFECT_CODES.items()
        if cat == category
    }


def summarize_defects(defect_list):
    by_category = {"critical": 0, "major": 0, "minor": 0}
    by_code = {}

    for d in defect_list:
        code = d["code"]
        qty = d.get("qty", 1)
        cat = classify_defect(code)
        by_category[cat] = by_category.get(cat, 0) + qty
        by_code[code] = by_code.get(code, 0) + qty

    return {
        "by_category": by_category,
        "by_code": by_code,
        "total": sum(by_category.values()),
        "has_critical": by_category["critical"] > 0
    }
