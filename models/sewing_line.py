from dataclasses import dataclass, field
from typing import List


@dataclass
class Operator:
    name: str
    skill_level: str
    operations: List[str] = field(default_factory=list)
    id: str = ""

    def to_dict(self):
        return self.__dict__.copy()

    @classmethod
    def from_dict(cls, data):
        return cls(**{k: v for k, v in data.items() if k in cls.__dataclass_fields__})


@dataclass
class WorkStation:
    station_no: int
    operation: str
    operator_id: str = ""
    target_pcs_per_hour: int = 0


@dataclass
class SewingLine:
    line_number: int
    stations: List[WorkStation] = field(default_factory=list)
    capacity_per_day: int = 0
    status: str = "active"
    id: str = ""

    def to_dict(self):
        d = self.__dict__.copy()
        d["stations"] = [s.__dict__.copy() for s in self.stations]
        return d

    @classmethod
    def from_dict(cls, data):
        data = data.copy()
        if "stations" in data:
            data["stations"] = [WorkStation(**s) for s in data["stations"]]
        return cls(**{k: v for k, v in data.items() if k in cls.__dataclass_fields__})
