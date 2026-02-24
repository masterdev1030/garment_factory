def calc_utilization(total_fabric_issued, total_fabric_used):
    if total_fabric_issued == 0:
        return 0
    return round((total_fabric_used / total_fabric_issued) * 100, 2)


def calc_waste(total_issued, total_used):
    waste = total_issued - total_used
    waste_pct = (waste / total_issued * 100) if total_issued > 0 else 0
    return {
        "issued": total_issued,
        "used": total_used,
        "waste": round(waste, 2),
        "waste_pct": round(waste_pct, 2),
    }


def analyze_end_bits(roll_lengths, marker_length):
    end_bits = []
    total_usable = 0
    total_waste = 0

    for i, roll_len in enumerate(roll_lengths):
        num_plies = int(roll_len / marker_length)
        used = num_plies * marker_length
        end_bit = round(roll_len - used, 2)
        end_bits.append({
            "roll": i + 1,
            "roll_length": roll_len,
            "plies_cut": num_plies,
            "used": round(used, 2),
            "end_bit": end_bit,
        })
        total_usable += used
        total_waste += end_bit

    return {
        "rolls": end_bits,
        "total_usable": round(total_usable, 2),
        "total_end_bit_waste": round(total_waste, 2),
        "avg_end_bit": round(total_waste / len(roll_lengths), 2) if roll_lengths else 0,
    }


def width_utilization(actual_widths, marker_width):
    results = []
    for i, w in enumerate(actual_widths):
        usable = min(w, marker_width)
        loss = w - usable if w > marker_width else marker_width - w
        results.append({
            "roll": i + 1,
            "actual_width": w,
            "marker_width": marker_width,
            "usable": usable,
            "width_loss": round(loss, 2),
            "short": w < marker_width
        })
    return results
