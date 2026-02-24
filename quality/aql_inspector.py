from config.constants import AQL_SAMPLE_SIZES, AQL_ACCEPT_REJECT


def get_sample_code(lot_size, inspection_level="II"):
    level_index = {"I": 0, "II": 1, "III": 2}.get(inspection_level, 1)
    for (low, high), samples in AQL_SAMPLE_SIZES.items():
        if low <= lot_size <= high:
            return samples[level_index]
    return list(AQL_SAMPLE_SIZES.values())[-1][level_index]


def determine_sample_size(lot_size, aql_level="2.5", inspection_level="II"):
    sample_size = get_sample_code(lot_size, inspection_level)
    accept_reject = AQL_ACCEPT_REJECT.get(sample_size, {})
    ar = accept_reject.get(str(aql_level), (0, 1))
    return sample_size, ar[0], ar[1]


def evaluate_inspection(total_defects, critical_defects, accept_num):
    if critical_defects > 0:
        return "fail"
    if total_defects <= accept_num:
        return "pass"
    return "fail"


def get_aql_summary(lot_size, aql_level="2.5"):
    sample, accept, reject = determine_sample_size(lot_size, aql_level)
    return {
        "lot_size": lot_size,
        "aql_level": aql_level,
        "sample_size": sample,
        "accept": accept,
        "reject": reject,
    }
