"""Core algorithms: merge sort, 0/1 knapsack, Dijkstra and TSP approximation."""
import heapq


def merge_sort_parcels(parcels):
    """Sort by earliest deadline, then higher priority, then parcel ID. O(n log n)."""
    if len(parcels) <= 1:
        return list(parcels)
    mid = len(parcels) // 2
    left = merge_sort_parcels(parcels[:mid])
    right = merge_sort_parcels(parcels[mid:])
    result, i, j = [], 0, 0
    key = lambda p: (p.deadline_hours, -p.priority, p.parcel_id)
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    return result + left[i:] + right[j:]


def knapsack_select(parcels, capacity):
    """Return the maximum-value parcel subset within integer weight capacity.
    Dynamic programming complexity: O(n * capacity) time and O(n * capacity) space.
    """
    if capacity < 0:
        raise ValueError("Capacity cannot be negative")
    n = len(parcels)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i, parcel in enumerate(parcels, start=1):
        for cap in range(capacity + 1):
            dp[i][cap] = dp[i-1][cap]
            if parcel.weight <= cap:
                dp[i][cap] = max(dp[i][cap], parcel.value + dp[i-1][cap-parcel.weight])
    chosen, cap = [], capacity
    for i in range(n, 0, -1):
        if dp[i][cap] != dp[i-1][cap]:
            parcel = parcels[i-1]
            chosen.append(parcel)
            cap -= parcel.weight
    chosen.reverse()
    return chosen, dp[n][capacity], dp


def dijkstra(graph, start):
    """Shortest distances and predecessor map from start. O((V+E) log V)."""
    if start not in graph:
        raise ValueError(f"Unknown graph node: {start}")
    distances = {node: float("inf") for node in graph}
    previous = {node: None for node in graph}
    distances[start] = 0.0
    queue = [(0.0, start)]
    while queue:
        dist, node = heapq.heappop(queue)
        if dist != distances[node]:
            continue
        for neighbour, weight in graph[node].items():
            if weight < 0:
                raise ValueError("Dijkstra requires non-negative edge weights")
            candidate = dist + weight
            if candidate < distances[neighbour]:
                distances[neighbour] = candidate
                previous[neighbour] = node
                heapq.heappush(queue, (candidate, neighbour))
    return distances, previous


def reconstruct_path(previous, start, end):
    if start == end:
        return [start]
    if end not in previous:
        return []
    path, node = [], end
    while node is not None:
        path.append(node)
        if node == start:
            break
        node = previous.get(node)
    if not path or path[-1] != start:
        return []
    return list(reversed(path))


def nearest_neighbour_tsp(distance_matrix, start):
    """Approximate a round-trip TSP route using nearest neighbour; O(k^2)."""
    if start not in distance_matrix:
        raise ValueError(f"Start node {start} is not in distance matrix")
    unvisited = set(distance_matrix) - {start}
    route, total, current = [start], 0.0, start
    while unvisited:
        reachable = [(distance_matrix[current].get(node, float("inf")), node)
                     for node in unvisited]
        distance, next_node = min(reachable)
        if distance == float("inf"):
            raise ValueError(f"No route from {current} to remaining destinations")
        route.append(next_node); total += distance
        current = next_node; unvisited.remove(next_node)
    if len(route) > 1:
        back = distance_matrix[current].get(start, float("inf"))
        if back == float("inf"):
            raise ValueError(f"No return route from {current} to {start}")
        total += back; route.append(start)
    return route, total
