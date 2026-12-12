"""Benchmark sorting and knapsack on generated data; saves CSV and chart."""
import csv, random, time
from pathlib import Path
from courier_planner.models import Parcel
from courier_planner.algorithms import merge_sort_parcels, knapsack_select

ROOT = Path(__file__).resolve().parent

def run_benchmark():
    random.seed(42)
    rows = []
    for n in (50, 100, 250, 500, 1000):
        data = [Parcel(f"P{i}", "Hub", random.randint(1, 10), random.random()*48,
                       random.randint(1, 5), random.randint(10, 100)) for i in range(n)]
        t0 = time.perf_counter(); merge_sort_parcels(data); sort_time = time.perf_counter()-t0
        # Capacity scales with n while keeping the DP demonstration practical.
        capacity = max(25, n * 3)
        t0 = time.perf_counter(); knapsack_select(data, capacity); dp_time = time.perf_counter()-t0
        rows.append((n, sort_time, dp_time, capacity))
    out = ROOT / "results"; out.mkdir(exist_ok=True)
    with open(out / "runtime_results.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f); writer.writerow(["parcel_count", "merge_sort_seconds", "knapsack_seconds", "capacity"]); writer.writerows(rows)
    try:
        import matplotlib.pyplot as plt
        sizes = [r[0] for r in rows]
        plt.figure(figsize=(8, 5)); plt.plot(sizes, [r[1] for r in rows], marker="o", label="Merge Sort")
        plt.plot(sizes, [r[2] for r in rows], marker="s", label="0/1 Knapsack DP")
        plt.xlabel("Number of parcels"); plt.ylabel("Runtime (seconds)")
        plt.title("Courier Planner: Algorithm Runtime Comparison"); plt.grid(True, alpha=.3); plt.legend(); plt.tight_layout()
        plt.savefig(out / "runtime_chart.png", dpi=160); plt.close()
        print(f"Chart saved to {out / 'runtime_chart.png'}")
    except ImportError:
        print("matplotlib not installed; CSV saved. Install requirements to create chart.")
    print(f"Benchmark data saved to {out / 'runtime_results.csv'}")
    for row in rows: print(f"n={row[0]:4} sort={row[1]:.6f}s knapsack={row[2]:.6f}s")

if __name__ == "__main__": run_benchmark()
