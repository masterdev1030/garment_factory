def plan_markers(size_ratios, fabric_width_inches):
    """
    size_ratios: {"S": 2, "M": 3, "L": 2, "XL": 1}
    Groups sizes into markers. Real factories use CAD for this,
    we just estimate.
    """
    markers = []
    sizes = list(size_ratios.keys())

    if len(sizes) <= 2:
        markers.append({
            "sizes": sizes,
            "pcs_per_ply": sum(size_ratios[s] for s in sizes),
            "estimated_length_yards": _estimate_length(len(sizes), fabric_width_inches),
        })
    else:
        mid = len(sizes) // 2
        group1 = sizes[:mid]
        group2 = sizes[mid:]

        markers.append({
            "sizes": group1,
            "pcs_per_ply": sum(size_ratios[s] for s in group1),
            "estimated_length_yards": _estimate_length(len(group1), fabric_width_inches),
        })
        markers.append({
            "sizes": group2,
            "pcs_per_ply": sum(size_ratios[s] for s in group2),
            "estimated_length_yards": _estimate_length(len(group2), fabric_width_inches),
        })

    return markers


def _estimate_length(num_sizes, fabric_width):
    base = 1.2 * num_sizes
    if fabric_width < 45:
        base *= 1.3
    return round(base, 2)


def calc_marker_efficiency(total_pattern_area, marker_length_yds, marker_width_inches):
    marker_area = marker_length_yds * 36 * marker_width_inches
    if marker_area == 0:
        return 0
    return round((total_pattern_area / marker_area) * 100, 1)
