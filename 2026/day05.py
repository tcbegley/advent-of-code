import sys
from collections import deque
from collections.abc import Callable
from functools import partial
from operator import mul

type Button = Callable[[int], int]


def make_divider(d: str) -> Button:
    d_int = int(d.removeprefix("/"))

    def divide(n: int) -> int:
        return n // d_int

    return divide


def make_appender(d: str) -> Button:
    def append(n: int) -> int:
        return int(str(n) + d)

    return append


def make_replacer(d1: str, d2: str) -> Button:
    def replace(n: int) -> int:
        return int(str(n).replace(d1, d2))

    return replace


def to_oct(n: int) -> int:
    return int(oct(n).removeprefix("0o"))


def bksp(n: int) -> int:
    if n2 := str(n)[:-1]:
        return int(n2)
    return 0


def parse_button(button: str) -> Button:
    if button.startswith("*"):
        return partial(mul, int(button.removeprefix("*")))
    if button.startswith("/"):
        return make_divider(button)
    if "->" in button:
        return make_replacer(*button.split("->"))
    if button == "oct":
        return to_oct
    if button == "bksp":
        return bksp

    return make_appender(button)


def load_data(path) -> list[Button]:
    with open(path) as f:
        return [
            parse_button(button)
            for button in f.read()
            .strip()
            .removeprefix("[")
            .removesuffix("]")
            .split("] [")
        ]


def bfs(buttons: list[Button], hook) -> int:
    queue = deque([(0, 0)])
    unique = {0}

    while queue:
        n, depth = queue.popleft()
        for button in buttons:
            n_new = button(n)
            if n_new not in unique and hook(n_new, depth):
                unique.add(n_new)
                queue.append((n_new, depth + 1))

    return sum(unique)


def part_1(buttons: list[Button]):
    return bfs(buttons, hook=lambda _, depth: depth < 3)


def part_2(buttons: list[Button]):
    return bfs(buttons, hook=lambda n, _: n < 10_000)


if __name__ == "__main__":
    buttons = load_data(sys.argv[1])
    print(f"Part 1: {part_1(buttons)}")
    print(f"Part 2: {part_2(buttons)}")
