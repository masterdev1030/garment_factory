from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, List


@dataclass
class Carton:
    carton_no: int
    size_qty_map: Dict[str, int] = field(default_factory=dict)
    net_weight_kg: float = 0.0
    gross_weight_kg: float = 0.0
    dimensions_cm: str = ""

    @property
    def total_pcs(self):
        return sum(self.size_qty_map.values())


@dataclass
class Shipment:
    order_id: str
    ship_date: str
    cartons: List[Carton] = field(default_factory=list)
    destination_port: str = ""
    vessel_name: str = ""
    container_number: str = ""
    status: str = "preparing"
    id: str = ""
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())

    @property
    def total_pcs(self):
        return sum(c.total_pcs for c in self.cartons)

    @property
    def total_cartons(self):
        return len(self.cartons)

    def to_dict(self):
        d = self.__dict__.copy()
        d["cartons"] = [
            {**c.__dict__, "size_qty_map": dict(c.size_qty_map)}
            for c in self.cartons
        ]
        return d

    @classmethod
    def from_dict(cls, data):
        data = data.copy()
        if "cartons" in data:
            data["cartons"] = [Carton(**c) for c in data["cartons"]]
        return cls(**{k: v for k, v in data.items() if k in cls.__dataclass_fields__})
