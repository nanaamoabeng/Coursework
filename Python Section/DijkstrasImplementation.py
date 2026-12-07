import math
import heapq

NaN = float('nan')

distances = [
    [0, float('NaN'), float('2'), float('NaN'), float('42'), float('12')],
    [float('50'), 0, float('21'), float('20'), float('16'), float('NaN')],
    [float('2'), float('21'), 0, float('51'), float('40'), float('NaN')],
    [float('19'), float('20'), float('NaN'), 0, float('42'), float('NaN')],
    [float('42'), float('NaN'), float(' 40'), float(' 42'), 0, float(' NaN')],
    [float(' 12'), float(' NaN'), float(' 22'), float(' 20'), float(' 43'), 0]
]

nodes = ['A', 'B', 'C', 'D', 'E', 'F']

def distance_to_time_hours(dist):
    if math.isnan(dist):
        return NaN
    if dist == 0:
        return 0.0
    if dist < 5:
        speed = 5.0
    elif dist <= 10:
        speed = 20.0
    else:
        speed = 30.0
    return dist / speed

travel_times = [
    [distance_to_time_hours(distances[i][j]) for j in range(6)]
    for i in range(6)
]

def dijkstra(matrix, start_idx=0):
    n = len(matrix)
    best = [float('inf')] * n
    parent = [None] * n
    best[start_idx] = 0.0
    pq = [(0.0, start_idx)]

    while pq:
        cost, u = heapq.heappop(pq)
        if cost > best[u]:
            continue
        for v in range(n):
            w = matrix[u][v]
            if not math.isnan(w) and w > 0:
                new_cost = cost + w
                if new_cost < best[v]:
                    best[v] = new_cost
                    parent[v] = u
                    heapq.heappush(pq, (new_cost, v))
    return best, parent

def get_path(parent, target_idx):
    path = []
    curr = target_idx
    while curr is not None:
        path.append(nodes[curr])
        curr = parent[curr]
    return " -> ".join(reversed(path))

dist_res, dist_par = dijkstra(distances, 0)
time_res, time_par = dijkstra(travel_times, 0)

print("--- SHORTEST DISTANCES FROM A ---")
for i in range(1, 6):
    print(f"A to {nodes[i]}: {dist_res[i]:.0f} miles (Path: {get_path(dist_par, i)})")

print("\n--- SHORTEST TRAVEL TIMES FROM A ---")
for i in range(1, 6):
    print(f"A to {nodes[i]}: {time_res[i]:.2f} hours (Path: {get_path(time_par, i)})")