from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Fabric:
    name: str
    composition: str
    gsm: int
    width_inches: float
    price_per_yard: float
    color: str = ""
    supplier: str = ""
    id: str = ""
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())

    def to_dict(self):
        return self.__dict__.copy()

    @classmethod
    def from_dict(cls, data):
        return cls(**{k: v for k, v in data.items() if k in cls.__dataclass_fields__})


@dataclass
class Trim:
    name: str
    trim_type: str
    unit: str
    price_per_unit: float
    supplier: str = ""
    id: str = ""
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())

    def to_dict(self):
        return self.__dict__.copy()

    @classmethod
    def from_dict(cls, data):
        return cls(**{k: v for k, v in data.items() if k in cls.__dataclass_fields__})
