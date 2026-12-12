# Intelligent Courier Planning System

A Python capstone prototype that combines parcel prioritization, capacity-constrained package selection, shortest-path routing and approximate multi-stop delivery planning.

## 1. Requirements
- Python 3.9 or newer
- matplotlib (optional; required only for the runtime chart)

## 2. Run the application
Open a terminal in this project folder:

```bash
python main.py
```

Change the vehicle capacity if required:

```bash
python main.py --capacity 30
```

Run tests:

```bash
python -m unittest discover -s tests -v
```

Generate runtime measurements and a chart:

```bash
python -m pip install -r requirements.txt
python benchmark.py
```

The benchmark writes `results/runtime_results.csv` and `results/runtime_chart.png`.

## 3. Algorithms used
| Requirement | Algorithm | Purpose | Complexity |
|---|---|---|---|
| Parcel sorting | Merge Sort | Earliest deadline first; priority breaks ties | O(n log n) |
| Packing | 0/1 Knapsack DP | Maximize parcel value under weight capacity | O(nW) time, O(nW) space |
| Shortest paths | Dijkstra | Find shortest road paths between delivery points | O((V+E) log V) with a heap |
| Multi-stop route | Nearest-neighbour TSP | Approximate a short depot-to-stops-and-back tour | O(k²) after distances are known |
| Performance | `time.perf_counter` | Compare algorithm runtimes | Depends on algorithm |

`W` is the integer vehicle capacity and `k` is the number of selected delivery locations. The nearest-neighbour TSP is an approximation and does not guarantee the globally shortest tour.

## 4. Project structure
```text
courier_planning_capstone/
├── main.py
├── benchmark.py
├── requirements.txt
├── README.md
├── courier_planner/
│   ├── models.py
│   ├── io_utils.py
│   ├── algorithms.py
│   └── planner.py
├── data/
│   ├── parcels.csv
│   └── roads.csv
├── tests/
│   └── test_algorithms.py
├── docs/
│   └── project_report.md
└── results/
    └── (created by benchmark.py)
```

## 5. Input data format
`parcels.csv` stores parcel ID, destination, weight (kg), deadline (hours), priority (1–5) and value. `roads.csv` stores undirected road links and distances in kilometres. All road distances must be non-negative because Dijkstra's algorithm is used.

## 6. Design assumptions and limitations
- One delivery trip and one vehicle are modelled per run.
- Parcel weights and vehicle capacity are whole-number kilograms for the DP table.
- A destination is visited once even if multiple selected parcels share it.
- Road links are treated as undirected and distances are static.
- Deadline sorting prioritizes the queue; the prototype does not model traffic, time windows, service duration or live GPS.
- Knapsack maximizes the supplied parcel value; the sample value is a simple score, not money.
- The route is a nearest-neighbour heuristic based on shortest-path distances. It is useful for a prototype but is not an exact TSP solver.

## 7. Suggested demonstration
1. Run `python main.py` and show the prioritized parcel queue.
2. Explain the DP capacity constraint and selected parcel list.
3. Explain Dijkstra's path for each route leg.
4. Explain why nearest-neighbour is an approximation.
5. Run the tests and `python benchmark.py`; show the CSV and runtime chart.
