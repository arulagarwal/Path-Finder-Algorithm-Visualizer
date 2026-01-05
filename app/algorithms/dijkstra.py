import heapq
import math
from app.utils.performance import measure_performance


def reconstruct_path(prev, end):
    path = []
    node = end
    while node is not None:
        path.append(node)
        node = prev.get(node)
    path.reverse()
    return path


@measure_performance
def dijkstra_steps(adj, start, goal):
    dist = {node: math.inf for node in adj}
    dist[start] = 0
    prev = {}
    heap = [(0, 0, start)]
    visited = set()
    steps = []
    visited_edges = set()

    while heap:
        f, g, u = heapq.heappop(heap)
        if u in visited:
            continue
        visited.add(u)

        for v, _ in adj[u]:
            if v in visited:
                visited_edges.add((u, v))

        path_nodes = reconstruct_path(prev, u)
        for idx in range(len(path_nodes) - 1):
            visited_edges.add((path_nodes[idx], path_nodes[idx + 1]))

        steps.append({
            "visited": list(visited),
            "visited_edges": list(visited_edges),
            "frontier": [item[-1] for item in heap],
            "path": path_nodes
        })

        if u == goal:
            break

        for v, weight in adj[u]:
            alt_g = dist[u] + weight
            if alt_g < dist[v]:
                dist[v] = alt_g
                prev[v] = u
                f_v = alt_g
                heapq.heappush(heap, (f_v, alt_g, v))

    return steps, reconstruct_path(prev, goal)