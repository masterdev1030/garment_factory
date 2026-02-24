def calc_variance(planned, actual):
    diff = actual - planned
    pct = (diff / planned * 100) if planned != 0 else 0
    return {
        "planned": planned,
        "actual": actual,
        "variance": round(diff, 4),
        "variance_pct": round(pct, 2),
        "favorable": diff <= 0,
    }


def cost_variance_report(planned_costs, actual_costs):
    """Both dicts should have keys like: fabric, trim, cmt"""
    report = {}
    total_planned = 0
    total_actual = 0

    for key in planned_costs:
        p = planned_costs[key]
        a = actual_costs.get(key, 0)
        report[key] = calc_variance(p, a)
        total_planned += p
        total_actual += a

    report["total"] = calc_variance(total_planned, total_actual)
    return report


def flag_overruns(variance_report, threshold_pct=5):
    flags = []
    for key, v in variance_report.items():
        if key == "total":
            continue
        if v["variance_pct"] > threshold_pct:
            flags.append({
                "item": key,
                "over_by_pct": v["variance_pct"],
                "amount": v["variance"],
            })
    return flags
