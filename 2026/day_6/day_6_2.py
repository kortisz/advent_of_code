import sys

input = sys.argv[1]

from collections import deque
from math import isqrt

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

N = isqrt(len(neighbors))

dA = dists[0]
B_index = next(i for i, c in enumerate(corners) if dA[c] == N-1)
dB = dists[B_index]

cords = {}
for light in neighbors:
    r = (dA[light] + dB[light] - (N-1)) // 2
    c = (dA[light] - dB[light] + (N-1)) // 2
    cords[light] = (r, c)

orientations = [
    lambda r, c: (r, c),
    lambda r, c: (r, -c),
    lambda r, c: (-r, c),
    lambda r, c: (-r, -c),
    lambda r, c: (c, r),
    lambda r, c: (c, -r),
    lambda r, c: (-c, r),
    lambda r, c: (-c, -r),
]

targets = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

placed = None

for f in orientations:
    t = {light: f(*pos) for light, pos in cords.items()}
    dx = targets[1][0] - t[1][0]
    dy = targets[1][1] - t[1][1]
    candidate = {light: (x + dx, y + dy) for light, (x, y) in t.items()}

    if candidate[2] == targets[2] and candidate[3] == targets[3]: 
        placed = candidate
        break

print(placed[2026])

#middle = next(light for light in neighbors if len({d[light] for d in dists}) == 1)
#print(middle)