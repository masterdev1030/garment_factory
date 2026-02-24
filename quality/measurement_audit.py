from config.settings import MEASUREMENT_TOLERANCE
from config.constants import MEASUREMENT_POINTS


def check_measurement(spec_value, actual_value, tolerance=None):
    if tolerance is None:
        tolerance = MEASUREMENT_TOLERANCE

    diff = abs(actual_value - spec_value)
    return {
        "spec": spec_value,
        "actual": actual_value,
        "diff": round(diff, 3),
        "tolerance": tolerance,
        "pass": diff <= tolerance
    }


def audit_garment(garment_type, spec_measurements, actual_measurements, tolerance=None):
    tops = (
        "T-Shirt", "Polo Shirt", "Dress Shirt", "Blouse",
        "Jacket", "Hoodie", "Sweatshirt", "Vest"
    )
    category = "tops" if garment_type in tops else "bottoms"
    points = MEASUREMENT_POINTS.get(category, [])

    results = []
    all_pass = True

    for point in points:
        spec_val = spec_measurements.get(point)
        actual_val = actual_measurements.get(point)
        if spec_val is None or actual_val is None:
            continue

        check = check_measurement(spec_val, actual_val, tolerance)
        check["point"] = point
        results.append(check)
        if not check["pass"]:
            all_pass = False

    return {
        "garment_type": garment_type,
        "results": results,
        "overall_pass": all_pass,
        "points_checked": len(results),
        "points_failed": sum(1 for r in results if not r["pass"])
    }
