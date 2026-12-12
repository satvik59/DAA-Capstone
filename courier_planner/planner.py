from .algorithms import merge_sort_parcels, knapsack_select, dijkstra, reconstruct_path, nearest_neighbour_tsp


def build_distance_matrix(graph, nodes):
    matrix = {}
    predecessors = {}
    for source in nodes:
        distances, previous = dijkstra(graph, source)
        matrix[source] = {target: distances.get(target, float("inf")) for target in nodes}
        predecessors[source] = previous
    return matrix, predecessors


def create_plan(parcels, graph, depot="Depot", capacity=25):
    if depot not in graph:
        raise ValueError(f"Depot '{depot}' is missing from graph")
    prioritized = merge_sort_parcels(parcels)
    selected, total_value, dp_table = knapsack_select(prioritized, capacity)
    destinations = list(dict.fromkeys(p.destination for p in selected))
    nodes = [depot] + [d for d in destinations if d != depot]
    if len(nodes) == 1:
        return {"prioritized": prioritized, "selected": selected, "total_value": total_value,
                "total_weight": sum(p.weight for p in selected), "route": [depot],
                "route_distance": 0.0, "route_segments": [], "dp_table": dp_table}
    matrix, predecessors = build_distance_matrix(graph, nodes)
    route, distance = nearest_neighbour_tsp(matrix, depot)
    segments = []
    for a, b in zip(route, route[1:]):
        path = reconstruct_path(predecessors[a], a, b)
        segments.append({"from": a, "to": b, "path": path, "distance": matrix[a][b]})
    return {"prioritized": prioritized, "selected": selected, "total_value": total_value,
            "total_weight": sum(p.weight for p in selected), "route": route,
            "route_distance": distance, "route_segments": segments, "dp_table": dp_table}
