from collections import Counter


def find_dist_from(index: int, char: str) -> tuple[int, int]:
    points = "roygbv"
    start = index
    while True:
        index += 1
        if points[index % len(points)] == char:
            return (index, index - start)


def solve_1(program: str) -> int:
    td = 0
    index = 0
    for c in program:
        index, dis = find_dist_from(index, c)
        td += dis
    return td


def solve_2(program: str) -> int:
    points = "roygbv"
    dists = {
        p: sorted(
            points,
            key=lambda pp: (
                points.index(pp) - points.index(p) % len(points) or len(points)
            ),
            reverse=True,
        )
        for p in points
    }
    counts = Counter(program)
    curr = "r"
    sorted_program = []
    while any(counts.values()):
        for choice in dists[curr]:
            if counts[choice] > 0:
                sorted_program.append(counts[choice] * choice)
                counts[choice] = 0
                curr = choice
                break
    return solve_1("".join(sorted_program))


def main():
    with open("input.txt", "r") as f:
        lines = [line.strip() for line in f.readlines()]
    for line in lines:
        print(solve_2(line))


if __name__ == "__main__":
    main()
