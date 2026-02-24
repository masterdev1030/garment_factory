SPREADING_METHODS = {
    "face-up": "All plies face up, single direction",
    "face-to-face": "Alternating face up/down, saves time",
    "one-way": "Nap/print requires all plies same direction",
}


def create_spreading_plan(num_plies, marker_length_yds, fabric_type="solid"):
    if fabric_type in ("stripe", "plaid", "nap", "print"):
        method = "one-way"
    elif num_plies > 50:
        method = "face-to-face"
    else:
        method = "face-up"

    max_ply_height = 100
    num_lays = -(-num_plies // max_ply_height)

    plan = {
        "method": method,
        "method_desc": SPREADING_METHODS[method],
        "total_plies": num_plies,
        "plies_per_lay": min(num_plies, max_ply_height),
        "number_of_lays": num_lays,
        "marker_length_yds": marker_length_yds,
        "total_fabric_yds": round(marker_length_yds * num_plies, 2),
    }

    # 1-2 inches each end
    ends_allowance = (2 / 36) * num_plies
    plan["ends_allowance_yds"] = round(ends_allowance, 2)
    plan["total_with_allowance"] = round(plan["total_fabric_yds"] + ends_allowance, 2)

    return plan


def calc_spreading_time(num_plies, marker_length_yds, method="face-up"):
    time_per_ply = marker_length_yds * 15  # ~15 seconds per ply per yard
    if method == "face-to-face":
        time_per_ply *= 0.7
    total_seconds = time_per_ply * num_plies
    return {
        "total_minutes": round(total_seconds / 60, 1),
        "per_ply_seconds": round(time_per_ply, 1),
    }
