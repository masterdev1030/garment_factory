def calc_cut_qty(size_ratios, total_order_qty):
    """
    Given ratio like S:M:L:XL = 1:2:2:1 and total 600,
    returns qty per size.
    """
    ratio_total = sum(size_ratios.values())
    if ratio_total == 0:
        return {}

    result = {}
    allocated = 0
    sizes = list(size_ratios.keys())

    for size in sizes[:-1]:
        qty = int(total_order_qty * size_ratios[size] / ratio_total)
        result[size] = qty
        allocated += qty

    # last size gets remainder
    result[sizes[-1]] = total_order_qty - allocated
    return result


def ratio_from_order(color_breakdown):
    ratio = {}
    for sq in color_breakdown.sizes:
        ratio[sq.size] = ratio.get(sq.size, 0) + sq.qty
    return ratio


def adjust_for_wastage(cut_qtys, wastage_pct=2):
    adjusted = {}
    for size, qty in cut_qtys.items():
        extra = max(1, int(qty * wastage_pct / 100))
        adjusted[size] = qty + extra
    return adjusted


def validate_cut_qty(cut_qtys, order_qtys):
    shortages = {}
    for size, needed in order_qtys.items():
        cut = cut_qtys.get(size, 0)
        if cut < needed:
            shortages[size] = needed - cut
    return shortages
