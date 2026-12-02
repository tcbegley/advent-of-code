import sys
from collections import Counter

JUMPS = {
    "r": {"r": 6, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5},
    "o": {"r": 5, "o": 6, "y": 1, "g": 2, "b": 3, "v": 4},
    "y": {"r": 4, "o": 5, "y": 6, "g": 1, "b": 2, "v": 3},
    "g": {"r": 3, "o": 4, "y": 5, "g": 6, "b": 1, "v": 2},
    "b": {"r": 2, "o": 3, "y": 4, "g": 5, "b": 6, "v": 1},
    "v": {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6},
}


def load_data(path) -> str:
    with open(path) as f:
        return f.read().strip()


def part_1(data: str) -> int:
    state, steps = "r", 0
    for next_state in data:
        steps += JUMPS[state][next_state]
        state = next_state
    return steps


def part_2(data: str) -> int:
    counts = Counter(data)
    rearranged = "".join(c * counts[c] for c in "rvbgyo")
    return part_1(rearranged)


if __name__ == "__main__":
    data = load_data(sys.argv[1])
    print(f"Part 1: {part_1(data)}")
    print(f"Part 2: {part_2(data)}")
