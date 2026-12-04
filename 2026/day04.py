import sys


def load_data(path) -> list[str]:
    with open(path) as f:
        return f.read().strip().split("\n")


def count_instructions(barcode: str) -> int:
    # look what what colours we've seen at each index modulo n. if we see two distinct
    # colours then we know we can't represent barcode with instruction set length n
    for n in range(1, len(barcode)):
        colours: dict[int, str] = {}
        for i, c in enumerate(barcode):
            if c == "?":
                continue
            if colours.setdefault(i % n, c) != c:
                # we previously placed a different colour at this index
                break
        else:
            # we didn't break, hence we didn't find a collision
            return n

    # if we didn't find a shorter set of instructions, the best we can do is to return
    # the length of the original barcode
    return len(barcode)


def part_1(data: list[str]) -> int:
    return sum(count_instructions(row) for row in data)


def part_2(data: list[str]) -> int:
    return count_instructions("".join(data))


if __name__ == "__main__":
    data = load_data(sys.argv[1])
    print(f"Part 1: {part_1(data)}")
    print(f"Part 2: {part_2(data)}")
