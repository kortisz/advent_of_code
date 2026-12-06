import sys

input = sys.argv[1]

from collections import deque

neighbors = {}

def parse(input):
    with open(input) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            light, rest = line.split("-")
            light = int(light)
            for other in rest.split(","):
                other = int(other)
                if light not in neighbors:
                    neighbors[light] = set()
                if other not in neighbors:
                    neighbors[other] = set()
                neighbors[light].add(other)
                neighbors[other].add(light)
    return neighbors

neighbors = parse(input)

corners = [light for light, n in neighbors.items() if len(n) == 2]
pos_middle = [light for light, n in neighbors.items() if len(n) == 4]

def bfs(start, neighbors):
    dist = {start: 0}
    queue = deque([start])
    while queue:
        curr = queue.popleft()
        for next in neighbors[curr]:
            if next not in dist:
                dist[next] = dist[curr] + 1
                queue.append(next)
    return dist

dists = [bfs(c, neighbors) for c in corners]

middle = next(light for light in neighbors if len({d[light] for d in dists}) == 1)
print(middle)