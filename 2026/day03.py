import sys
from itertools import product

type Point = tuple[int, int]


def load_data(path) -> set[Point]:
    with open(path) as f:
        return {
            (r, c)
            for r, row in enumerate(f.read().strip().split("\n"))
            for c, v in enumerate(row)
            if v == "#"
        }


def square(p1: Point, p2: Point) -> tuple[Point, Point]:
    """
    Given two points on the top edge of a square, compute the two remaining points.
    """
    r1, c1 = p1
    r2, c2 = p2
    dr = r2 - r1
    dc = c2 - c1

    return (r1 - dc, c1 + dr), (r2 - dc, c2 + dr)


def part_1(points: set[Point]) -> int:
    count = 0
    for p1, p2 in product(points, repeat=2):
        if not (p1[0] == p2[0] and p1[1] < p2[1]):
            # square not rotated, so top edge is flat (points in same row), and
            # assume wlog p1 to the left of p2 so we don't double count
            continue
        count += all(loc in points for loc in square(p1, p2))

    return count


def part_2(points: set[Point]) -> int:
    count = 0
    for p1, p2 in product(points, repeat=2):
        if not (p1[0] <= p2[0] and p1[1] < p2[1]):
            # assume wlog that p1 is strictly to the left of p2, and that it's either
            # in the same row or above. otherwise we double count squares
            continue
        count += all(loc in points for loc in square(p1, p2))

    return count


if __name__ == "__main__":
    points = load_data(sys.argv[1])
    print(f"Part 1: {part_1(points)}")
    print(f"Part 2: {part_2(points)}")
