import math

# Adjacency matrix of distances between nodes (in kilometers)
distances = [
    [0, float('NaN'), float('2'), float('NaN'), float('42'), float('12')],
    [float('50'), 0, float('21'), float('20'), float('16'), float('NaN')],
    [float('2'), float('21'), 0, float('51'), float('40'), float('NaN')],
    [float('19'), float('20'), float('NaN'), 0, float('42'), float('NaN')],
    [float('42'), float('NaN'), float(' 40'), float(' 42'), 0, float(' NaN')],
    [float(' 12'), float(' NaN'), float(' 22'), float(' 20'), float(' 43'), 0]
]

# List of node labels
nodes = ['A', 'B', 'C', 'D', 'E', 'F']

# Function to convert distance to travel time in hours based on speed rules
def distance_to_time_hours(dist):
    if math.isnan(dist):
        return float('nan')
    if dist == 0:
        return 0.0
    
    if dist < 5:
        speed = 5.0
    elif dist <= 10:
        speed = 20.0
    else:
        speed = 30.0
        
    return dist / speed

# Create the adjacency matrix of travel times
travel_times = [
    [distance_to_time_hours(distances[i][j]) for j in range(6)]
    for i in range(6)
]

# Print the adjacency matrix of travel times
print("Adjacency matrix of rush-hour travel times (hours):")
header = "      " + " ".join(f"{n:>7}" for n in nodes)
print(header)
print("-" * len(header))
for i, row in enumerate(travel_times):
    formatted_row = " ".join(
        f"{'NaN':>7}" if math.isnan(val) else f"{val:>7.2f}"
        for val in row
    )
    print(f"{nodes[i]:>4} | {formatted_row}")