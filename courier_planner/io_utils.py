import csv
from pathlib import Path
from .models import Parcel

def load_parcels(path):
    parcels = []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            parcels.append(Parcel(
                parcel_id=row["parcel_id"], destination=row["destination"],
                weight=int(row["weight"]), deadline_hours=float(row["deadline_hours"]),
                priority=int(row["priority"]), value=int(row["value"])))
    return parcels

def load_graph(path):
    graph = {}
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            a, b, d = row["source"], row["destination"], float(row["distance"])
            graph.setdefault(a, {})[b] = d
            graph.setdefault(b, {})[a] = d
    return graph
