import json
import uuid
from pathlib import Path

from config.settings import DATA_DIR


class JsonStore:

    def __init__(self, entity_type):
        self.dir = DATA_DIR / entity_type
        self.dir.mkdir(parents=True, exist_ok=True)

    def _filepath(self, id):
        return self.dir / f"{id}.json"

    def save(self, data):
        if not data.get("id"):
            data["id"] = str(uuid.uuid4())[:8]
        with open(self._filepath(data["id"]), "w") as f:
            json.dump(data, f, indent=2)
        return data["id"]

    def get(self, id):
        fp = self._filepath(id)
        if not fp.exists():
            return None
        with open(fp) as f:
            return json.load(f)

    def list_all(self):
        results = []
        for fp in sorted(self.dir.glob("*.json")):
            with open(fp) as f:
                results.append(json.load(f))
        return results

    def update(self, id, updates):
        data = self.get(id)
        if data is None:
            raise ValueError(f"Record {id} not found")
        data.update(updates)
        with open(self._filepath(id), "w") as f:
            json.dump(data, f, indent=2)
        return data

    def delete(self, id):
        fp = self._filepath(id)
        if fp.exists():
            fp.unlink()
            return True
        return False

    def find(self, **kwargs):
        results = []
        for item in self.list_all():
            if all(item.get(k) == v for k, v in kwargs.items()):
                results.append(item)
        return results
