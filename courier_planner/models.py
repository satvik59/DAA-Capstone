from dataclasses import dataclass

@dataclass
class Parcel:
    parcel_id: str
    destination: str
    weight: int
    deadline_hours: float
    priority: int
    value: int

@dataclass
class Edge:
    source: str
    destination: str
    distance: float
