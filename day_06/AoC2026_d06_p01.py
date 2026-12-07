import re
import math
from collections import defaultdict, deque

FILE = 'puzzle_input.txt'

# read input as list of lists
with open(FILE, "r") as f:
    light_connections = [line.rstrip() for line in f]

all_light_ids = set()
graph = defaultdict(list)

for connection in light_connections:
    first, *rest = re.split('-|,', connection)

    all_light_ids.add(first)

    for other in rest:
        all_light_ids.add(int(other))
        graph[first].append(other)
        graph[other].append(first)

queue = deque([])
visited = set()
order = []

for key in graph:
    if len(graph[key]) == 2:
        queue.append(key)
        visited.add(key)

while queue:
    node = queue.popleft()
    order.append(node)
    for neighbor in graph[node]:
        if neighbor not in visited:
            visited.add(neighbor)
            queue.append(neighbor)

print(order)
