from models import SewingLine, WorkStation
from storage.json_store import JsonStore

_lines = JsonStore("sewing_lines")


def create_line(line_number, capacity_per_day=0):
    line = SewingLine(line_number=line_number, capacity_per_day=capacity_per_day)
    return _lines.save(line.to_dict())


def balance_line(style, num_operators, working_mins_per_day=480):
    """Pitch time based line balancing."""
    if not style.operations:
        return [], 0

    total_smv = style.total_smv
    pitch_time = total_smv / num_operators

    stations = []
    current_station = 1
    accumulated = 0
    station_ops = []

    for op in style.operations:
        accumulated += op.smv
        station_ops.append(op.name)

        if accumulated >= pitch_time * current_station:
            ws = WorkStation(
                station_no=current_station,
                operation=", ".join(station_ops),
                target_pcs_per_hour=int(60 / pitch_time) if pitch_time > 0 else 0
            )
            stations.append(ws)
            station_ops = []
            current_station += 1

    if station_ops:
        ws = WorkStation(
            station_no=current_station,
            operation=", ".join(station_ops),
            target_pcs_per_hour=int(60 / pitch_time) if pitch_time > 0 else 0
        )
        stations.append(ws)

    expected_output = int(working_mins_per_day / pitch_time) if pitch_time > 0 else 0
    return stations, expected_output


def calc_bottleneck(stations):
    if not stations:
        return None, 0

    max_time = 0
    bottleneck = None
    for ws in stations:
        if ws.target_pcs_per_hour > 0:
            cycle = 60 / ws.target_pcs_per_hour
            if cycle > max_time:
                max_time = cycle
                bottleneck = ws
    return bottleneck, max_time


def get_line(line_id):
    data = _lines.get(line_id)
    if data:
        return SewingLine.from_dict(data)
    return None


def list_lines():
    return [SewingLine.from_dict(d) for d in _lines.list_all()]
