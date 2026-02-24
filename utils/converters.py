def yards_to_meters(yards):
    return yards * 0.9144


def meters_to_yards(meters):
    return meters / 0.9144


def lbs_to_kg(lbs):
    return lbs * 0.453592


def kg_to_lbs(kg):
    return kg / 0.453592


def dozen_to_pieces(dozens):
    return int(dozens * 12)


def pieces_to_dozen(pcs):
    return pcs / 12


def inches_to_cm(inches):
    return inches * 2.54


def cm_to_inches(cm):
    return cm / 2.54


def smv_to_sam(smv, allowance_pct=15):
    """SMV to Standard Allowed Minutes (with personal/fatigue allowance)"""
    return smv * (1 + allowance_pct / 100)


def gsm_to_osy(gsm):
    return gsm * 0.02949


def osy_to_gsm(osy):
    return osy / 0.02949
