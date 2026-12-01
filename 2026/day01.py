import sys
from collections import Counter


def load_data(path) -> Counter[str]:
    with open(path) as f:
        return Counter(f.read().strip().split("\n"))


def product_of_ids(counts: list[tuple[str, int]]):
    result = 1
    for id_, _ in counts:
        result *= int(id_)
    return result


def part_1(data: Counter[str]) -> int:
    return product_of_ids(data.most_common(n=3))


def part_2(data: Counter[str]) -> int:
    return product_of_ids(data.most_common()[-3:])


if __name__ == "__main__":
    data = load_data(sys.argv[1])
    print(f"Part 1: {part_1(data)}")
    print(f"Part 2: {part_2(data)}")
