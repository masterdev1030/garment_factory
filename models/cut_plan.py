from dataclasses import dataclass, field
from datetime import datetime
from typing import List


@dataclass
class MarkerInfo:
    marker_id: str
    sizes: List[str]
    length_yards: float
    width_inches: float
    efficiency_pct: float = 0.0


@dataclass
class CutPlan:
    order_id: str
    fabric_id: str
    markers: List[MarkerInfo] = field(default_factory=list)
    total_plies: int = 0
    spreading_method: str = "face-up"
    id: str = ""
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())

    def to_dict(self):
        d = self.__dict__.copy()
        d["markers"] = [m.__dict__.copy() for m in self.markers]
        return d

    @classmethod
    def from_dict(cls, data):
        data = data.copy()
        if "markers" in data:
            data["markers"] = [MarkerInfo(**m) for m in data["markers"]]
        return cls(**{k: v for k, v in data.items() if k in cls.__dataclass_fields__})
