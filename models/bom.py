from dataclasses import dataclass, field
from datetime import datetime
from typing import List


@dataclass
class BomLine:
    material_id: str
    material_type: str
    consumption_per_pc: float
    uom: str
    wastage_pct: float = 3.0

    @property
    def effective_consumption(self):
        return self.consumption_per_pc * (1 + self.wastage_pct / 100)


@dataclass
class BillOfMaterials:
    style_id: str
    order_id: str
    lines: List[BomLine] = field(default_factory=list)
    id: str = ""
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())

    def to_dict(self):
        d = self.__dict__.copy()
        d["lines"] = [line.__dict__.copy() for line in self.lines]
        return d

    @classmethod
    def from_dict(cls, data):
        data = data.copy()
        if "lines" in data:
            data["lines"] = [BomLine(**ln) for ln in data["lines"]]
        return cls(**{k: v for k, v in data.items() if k in cls.__dataclass_fields__})
