import shutil
from datetime import datetime
from pathlib import Path

from config.settings import DATA_DIR, OUTPUT_DIR


def ensure_dirs():
    for d in [DATA_DIR, OUTPUT_DIR]:
        d.mkdir(parents=True, exist_ok=True)


def backup_data(backup_name=None):
    if backup_name is None:
        backup_name = f"backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    backup_dir = DATA_DIR.parent / "backups" / backup_name
    if DATA_DIR.exists():
        shutil.copytree(DATA_DIR, backup_dir)
    return str(backup_dir)


def list_entities():
    if not DATA_DIR.exists():
        return []
    return [d.name for d in DATA_DIR.iterdir() if d.is_dir()]


def get_data_size():
    total = 0
    if DATA_DIR.exists():
        for f in DATA_DIR.rglob("*.json"):
            total += f.stat().st_size
    return total


def clean_output():
    if OUTPUT_DIR.exists():
        for f in OUTPUT_DIR.iterdir():
            if f.is_file():
                f.unlink()
