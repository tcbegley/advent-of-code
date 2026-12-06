import sys
from collections import deque
from itertools import product
from math import sqrt


def process_line(line):
    id_, nbrs = line.split("-")
    int_nbrs = [int(nbr) for nbr in nbrs.split(",")]
    return int(id_), int_nbrs


def load_data(path):
    with open(path) as f:
        lines = [process_line(line) for line in f.read().strip().split("\n")]

    graph = {}
    for id_, nbrs in lines:
        for nbr in nbrs:
            graph.setdefault(id_, set()).add(nbr)
            graph.setdefault(nbr, set()).add(id_)

    return graph


def part_1(graph):
    # corners have 2 neighbours
    corners = [id_ for id_, nbrs in graph.items() if len(nbrs) == 2]
    queue = deque(corners)
    seen = set(corners)

    while queue:
        light = queue.popleft()
        for nbr in graph[light]:
            if nbr in seen:
                continue
            seen.add(nbr)
            queue.append(nbr)

    return light


def bfs(source, target, graph):
    queue = deque([(source, 0)])
    seen = {source}

    while queue:
        light, dist = queue.popleft()
        if light == target:
            return dist
        for nbr in graph[light]:
            if nbr in seen:
                continue
            seen.add(nbr)
            queue.append((nbr, dist + 1))


def l1(loc1, loc2):
    x1, y1 = loc1
    x2, y2 = loc2
    return abs(x1 - x2) + abs(y1 - y2)


def part_2(graph):
    fixed = [(1, (47, 30)), (2, (29, 59)), (3, (56, 35))]
    dist = {}
    for id_, coords in fixed:
        dist[id_] = bfs(id_, 2026, graph)
        print(f"{id_=}, {coords=}, dist={dist[id_]}")

    side_length = int(sqrt(len(graph)))
    x_range = (29, 56 - side_length + 1)
    y_range = (30, 59 - side_length + 1)

    for x, y in product(range(*x_range), range(*y_range)):
        if all(l1((x, y), loc) == dist[id_] for id_, loc in fixed):
            print(x, y)


if __name__ == "__main__":
    graph = load_data(sys.argv[1])
    print(f"Part 1: {part_1(graph)}")
    print(f"Part 2: {part_2(graph)}")
