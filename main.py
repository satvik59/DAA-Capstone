import argparse
from pathlib import Path
from courier_planner.io_utils import load_parcels, load_graph
from courier_planner.planner import create_plan

ROOT = Path(__file__).resolve().parent

def main():
    parser = argparse.ArgumentParser(description="Intelligent Courier Planning System")
    parser.add_argument("--capacity", type=int, default=25, help="Vehicle weight capacity")
    parser.add_argument("--depot", default="Depot", help="Starting/ending depot node")
    parser.add_argument("--parcels", default=str(ROOT / "data" / "parcels.csv"))
    parser.add_argument("--roads", default=str(ROOT / "data" / "roads.csv"))
    args = parser.parse_args()
    parcels, graph = load_parcels(args.parcels), load_graph(args.roads)
    plan = create_plan(parcels, graph, args.depot, args.capacity)
    print("\n========== INTELLIGENT COURIER PLANNER ==========")
    print(f"Vehicle capacity: {args.capacity} kg")
    print("\n1) PRIORITIZED PARCEL QUEUE")
    for p in plan["prioritized"]:
        print(f"{p.parcel_id}: {p.destination:12} deadline={p.deadline_hours:>4}h priority={p.priority} weight={p.weight}kg value={p.value}")
    print("\n2) OPTIMAL PACKING PLAN (0/1 KNAPSACK)")
    for p in plan["selected"]:
        print(f"  + {p.parcel_id} -> {p.destination} ({p.weight}kg, value {p.value})")
    print(f"Selected {len(plan['selected'])}/{len(parcels)} parcels | weight={plan['total_weight']}kg | value={plan['total_value']}")
    print("\n3) DELIVERY ROUTE")
    print(" -> ".join(plan["route"]))
    print(f"Estimated route distance: {plan['route_distance']:.1f} km")
    for seg in plan["route_segments"]:
        print(f"  {seg['from']} to {seg['to']}: {' -> '.join(seg['path'])} ({seg['distance']:.1f} km)")
    print("\nNote: Nearest-neighbour is a heuristic approximation, not a guaranteed optimal TSP route.")

if __name__ == "__main__":
    main()
