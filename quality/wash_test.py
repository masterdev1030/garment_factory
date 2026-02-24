SHRINKAGE_TOLERANCE = 3.0
COLOR_FASTNESS_MIN = 3.5
PILLING_MIN = 3.0


def calc_shrinkage(before, after):
    if before == 0:
        return 0
    return round(((before - after) / before) * 100, 2)


def evaluate_wash_test(test_data):
    length_shrink = calc_shrinkage(
        test_data["length_before"], test_data["length_after"]
    )
    width_shrink = calc_shrinkage(
        test_data["width_before"], test_data["width_after"]
    )

    results = {
        "length_shrinkage_pct": length_shrink,
        "width_shrinkage_pct": width_shrink,
        "color_fastness_wash": test_data.get("color_fastness_wash", 0),
        "color_fastness_rub": test_data.get("color_fastness_rub", 0),
        "pilling_grade": test_data.get("pilling_grade", 0),
    }

    failures = []
    if abs(length_shrink) > SHRINKAGE_TOLERANCE:
        failures.append(f"Length shrinkage {length_shrink}% exceeds {SHRINKAGE_TOLERANCE}%")
    if abs(width_shrink) > SHRINKAGE_TOLERANCE:
        failures.append(f"Width shrinkage {width_shrink}% exceeds {SHRINKAGE_TOLERANCE}%")
    if results["color_fastness_wash"] < COLOR_FASTNESS_MIN:
        failures.append(f"Wash fastness {results['color_fastness_wash']} below {COLOR_FASTNESS_MIN}")
    if results["color_fastness_rub"] < COLOR_FASTNESS_MIN:
        failures.append(f"Rub fastness {results['color_fastness_rub']} below {COLOR_FASTNESS_MIN}")
    if results["pilling_grade"] < PILLING_MIN:
        failures.append(f"Pilling grade {results['pilling_grade']} below {PILLING_MIN}")

    results["pass"] = len(failures) == 0
    results["failures"] = failures
    return results


def create_wash_test(style_id, wash_type, test_data):
    result = evaluate_wash_test(test_data)
    result["style_id"] = style_id
    result["wash_type"] = wash_type
    return result
