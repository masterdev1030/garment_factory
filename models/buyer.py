from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Buyer:
    name: str
    code: str
    country: str
    contact_person: str = ""
    email: str = ""
    phone: str = ""
    address: str = ""
    id: str = ""
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())

    def to_dict(self):
        return self.__dict__.copy()

    @classmethod
    def from_dict(cls, data):
        return cls(**{k: v for k, v in data.items() if k in cls.__dataclass_fields__})
