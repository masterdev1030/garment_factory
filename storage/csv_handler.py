import csv
from pathlib import Path

from config.settings import OUTPUT_DIR


def write_csv(filename, rows, headers=None):
    filepath = OUTPUT_DIR / filename
    filepath.parent.mkdir(parents=True, exist_ok=True)

    with open(filepath, "w", newline="") as f:
        writer = csv.writer(f)
        if headers:
            writer.writerow(headers)
        writer.writerows(rows)
    return str(filepath)


def read_csv(filepath):
    filepath = Path(filepath)
    if not filepath.exists():
        return [], []

    with open(filepath, newline="") as f:
        reader = csv.reader(f)
        rows = list(reader)

    if not rows:
        return [], []
    return rows[0], rows[1:]


def dict_to_csv(filename, data, fieldnames=None):
    if not data:
        return None

    filepath = OUTPUT_DIR / filename
    filepath.parent.mkdir(parents=True, exist_ok=True)

    if fieldnames is None:
        fieldnames = list(data[0].keys())

    with open(filepath, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)
    return str(filepath)
