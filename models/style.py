from dataclasses import dataclass, field
from datetime import datetime
from typing import List


@dataclass
class Operation:
    name: str
    seam_type: str
    smv: float
    machine_type: str


@dataclass
class Style:
    style_number: str
    description: str
    garment_type: str
    operations: List[Operation] = field(default_factory=list)
    id: str = ""
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())

    @property
    def total_smv(self):
        return sum(op.smv for op in self.operations)

    def to_dict(self):
        d = self.__dict__.copy()
        d["operations"] = [op.__dict__.copy() for op in self.operations]
        return d

    @classmethod
    def from_dict(cls, data):
        data = data.copy()
        if "operations" in data:
            data["operations"] = [Operation(**op) for op in data["operations"]]
        return cls(**{k: v for k, v in data.items() if k in cls.__dataclass_fields__})
