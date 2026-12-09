from pathlib import Path
from collections import defaultdict, deque


with open(Path(__file__).parent / 'input.txt') as f:
    lines = f.read().strip().splitlines()

def build_graph(lines):
    graph = defaultdict(set)
    for line in lines:
        light, rest = line.split('-', 1)
        light = int(light)
        for other in rest.split(','):
            other = int(other)
            graph[light].add(other)
            graph[other].add(light)
    return graph

def bfs(graph, start):
    dist = {start: 0}
    q = deque([start])
    while q:
        light = q.popleft()
        for other in graph[light]:
            if other not in dist:
                dist[other] = dist[light] + 1
                q.append(other)
    return dist

def day6_part1(lines):
    graph = build_graph(lines)
    corners = [light for light in graph if len(graph[light]) == 2]
    d1, d2, d3 = bfs(graph, corners[0]), bfs(graph, corners[1]), bfs(graph, corners[2])
    for light in graph:
        if d1[light] == d2[light] == d3[light]:
            return light

def day6_part2(lines, pins, target):
    graph = build_graph(lines)
    corners = [light for light in graph if len(graph[light]) == 2]

    # corner A is (0, 0); corner B is the nearest other corner, on the same edge at (0, s-1)
    a = corners[0]
    dist_a = bfs(graph, a)
    b = min(corners[1:], key=lambda c: dist_a[c])
    dist_b = bfs(graph, b)
    edge = dist_a[b]  # this is s - 1

    # dist_a = row + col, dist_b = row + (edge - col)  ->  solve for row, col
    grid = {}
    for light in graph:
        col = (dist_a[light] - dist_b[light] + edge) // 2
        row = dist_a[light] - col
        grid[light] = (row, col)

    # try all 8 orientations: optionally swap axes, then flip each axis
    for swap in (False, True):
        for sx in (1, -1):
            for sy in (1, -1):
                def orient(light):
                    row, col = grid[light]
                    if swap:
                        row, col = col, row
                    return sx * row, sy * col

                # slide the grid so light 1 lands on its pin
                x1, y1 = orient(1)
                dx, dy = pins[1][0] - x1, pins[1][1] - y1

                # check that lights 2 and 3 land on theirs too
                ok = True
                for light in (2, 3):
                    x, y = orient(light)
                    if (x + dx, y + dy) != pins[light]:
                        ok = False
                if ok:
                    x, y = orient(target)
                    return f'{x + dx},{y + dy}'

print(day6_part1(lines))
print(day6_part2(lines, {1: (47, 30), 2: (29, 59), 3: (56, 35)}, 2026))