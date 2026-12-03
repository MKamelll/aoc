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


def main():
    with open("input.txt", "r") as f:
        lines = [line.strip() for line in f.readlines()]
    for line in lines:
        print(solve_1(line))


if __name__ == "__main__":
    main()
