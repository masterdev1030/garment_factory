from config.settings import OPERATOR_COST_PER_MINUTE, OVERHEAD_PERCENTAGE


def calc_fabric_consumption(length_yds, width_inches, pcs_per_marker, wastage_pct=3):
    consumption_per_pc = length_yds / pcs_per_marker
    return consumption_per_pc * (1 + wastage_pct / 100)


def calc_marker_efficiency(garment_area_sqin, marker_area_sqin):
    if marker_area_sqin == 0:
        return 0
    return (garment_area_sqin / marker_area_sqin) * 100


def calc_line_efficiency(produced_mins, available_mins):
    if available_mins == 0:
        return 0
    return (produced_mins / available_mins) * 100


def calc_cmt_cost(total_smv, sam_allowance_pct=15):
    sam = total_smv * (1 + sam_allowance_pct / 100)
    labor = sam * OPERATOR_COST_PER_MINUTE
    overhead = labor * (OVERHEAD_PERCENTAGE / 100)
    return round(labor + overhead, 4)


def calc_fob_price(fabric_cost, trim_cost, cmt_cost, margin_pct=10, freight_per_pc=0.15):
    subtotal = fabric_cost + trim_cost + cmt_cost + freight_per_pc
    return round(subtotal * (1 + margin_pct / 100), 4)


def calc_earned_minutes(pcs_produced, smv):
    return pcs_produced * smv


def calc_daily_capacity(working_hours, num_operators, avg_efficiency_pct, smv):
    available_mins = working_hours * 60 * num_operators
    earned_mins = available_mins * (avg_efficiency_pct / 100)
    if smv == 0:
        return 0
    return int(earned_mins / smv)


def calc_order_duration(total_qty, daily_capacity):
    if daily_capacity == 0:
        return float('inf')
    return -(-total_qty // daily_capacity)
