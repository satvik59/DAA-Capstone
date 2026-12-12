# Capstone Project Report: Intelligent Courier Planning System

## Abstract
The Intelligent Courier Planning System is a Python prototype for planning a courier delivery trip. It accepts parcel details and a road network, sorts parcels by deadline and priority, chooses a high-value subset within vehicle capacity, computes shortest paths between delivery points and constructs an approximate delivery tour. It also includes unit tests and runtime benchmarking.

## Phase 1 — Courier Problem Design and Planning
The input consists of parcels (ID, destination, weight, deadline, priority and value), a vehicle capacity and a weighted graph. Each delivery point is a graph vertex and each road is an undirected weighted edge measured in kilometres. The depot is the start and end point. The design separates data models, input/output, algorithms and orchestration so each component can be tested independently.

## Phase 2 — Package Prioritization and Box Filling
Merge Sort orders parcels by earliest deadline, then higher priority, then parcel ID. This provides deterministic O(n log n) sorting. A 0/1 Knapsack dynamic-programming table selects a subset whose total weight does not exceed vehicle capacity while maximizing total parcel value. Each parcel can be selected at most once. The application prints the selected parcels, total weight and total value.

## Phase 3 — Route Maker and Graph Processing
Dijkstra's algorithm calculates shortest road distances from each selected location. The resulting pairwise shortest-distance matrix is passed to a nearest-neighbour TSP heuristic. Starting at the depot, the heuristic repeatedly visits the closest unvisited delivery point and then returns to the depot. The implementation reconstructs the road-by-road path for each route leg. Nearest-neighbour is an approximation and may not produce the optimal TSP tour.

## Phase 4 — Performance Testing and Optimization
`benchmark.py` generates reproducible synthetic parcel sets of increasing sizes, measures Merge Sort and Knapsack execution with `time.perf_counter`, and exports measurements to CSV. If matplotlib is installed, it also saves a runtime comparison chart. The measured values depend on the computer, Python version and current system load; they should be recorded from the machine used for the final demonstration rather than invented in this report.

## Phase 5 — Final Demonstration
The main demonstration is `python main.py`. Automated checks are run using `python -m unittest discover -s tests -v`. The benchmark is run using `python benchmark.py`. Screenshots can be captured from the terminal showing the prioritized queue, packing plan, route, test results and runtime chart.

## Conclusion
The prototype integrates sorting, dynamic programming, graph shortest paths and a TSP approximation in one workflow. It demonstrates how algorithmic components can work together to make a basic courier plan. Future work can add live traffic, time windows, multiple vehicles, fractional weights, a map interface and stronger TSP optimization such as 2-opt or branch-and-bound.
