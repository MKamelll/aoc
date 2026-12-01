from collections import Counter
import math


def solve_1(lines: list[str]) -> int:
    counts = Counter(lines)
    most_commons = [int(i[0]) for i in counts.most_common(3)]
    return math.prod(most_commons)


def solve_2(lines: list[str]) -> int:
    counts = Counter(lines)
    least_commons = [int(i[0]) for i in counts.most_common()[-3:]]
    return math.prod(least_commons)


def main():
    with open("input.txt") as f:
        lines = [line.strip() for line in f.readlines()]
    print(solve_2(lines))


if __name__ == "__main__":
    main()
