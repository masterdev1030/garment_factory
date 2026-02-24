from dataclasses import dataclass, field
from datetime import datetime
from typing import List


@dataclass
class SizeQty:
    size: str
    qty: int


@dataclass
class ColorBreakdown:
    color: str
    color_code: str
    sizes: List[SizeQty] = field(default_factory=list)

    @property
    def total_qty(self):
        return sum(s.qty for s in self.sizes)


@dataclass
class Order:
    po_number: str
    buyer_id: str
    style_id: str
    colors: List[ColorBreakdown] = field(default_factory=list)
    order_date: str = ""
    ship_date: str = ""
    status: str = "pending"
    remarks: str = ""
    id: str = ""
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())

    @property
    def total_qty(self):
        return sum(c.total_qty for c in self.colors)

    def to_dict(self):
        d = self.__dict__.copy()
        d["colors"] = [
            {
                "color": c.color,
                "color_code": c.color_code,
                "sizes": [{"size": s.size, "qty": s.qty} for s in c.sizes]
            }
            for c in self.colors
        ]
        return d

    @classmethod
    def from_dict(cls, data):
        data = data.copy()
        if "colors" in data:
            data["colors"] = [
                ColorBreakdown(
                    color=c["color"],
                    color_code=c["color_code"],
                    sizes=[SizeQty(**s) for s in c.get("sizes", [])]
                )
                for c in data["colors"]
            ]
        return cls(**{k: v for k, v in data.items() if k in cls.__dataclass_fields__})
