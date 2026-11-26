import numpy as np


def solve_2(lines: list[str]) -> int:
    grid = np.array([list(line) for line in lines])
    rows, cols = grid.shape

    counts = np.zeros(cols, dtype=int)
    start_col = np.where(grid[0] == "S")[0][0]
    counts[start_col] = 1
    for r in range(rows - 1):
        next_counts = np.zeros(cols, dtype=int)
        for c, count in enumerate(counts):
            if count == 0:
                continue

            if grid[r + 1, c] == "^":
                if c - 1 >= 0:
                    next_counts[c - 1] += count
                if c + 1 < cols:
                    next_counts[c + 1] += count
            else:
                next_counts[c] += count
        counts = next_counts
    return int(counts.sum())


def solve_1(lines: list[str]) -> int:
    grid = np.array([list(line) for line in lines])
    for (r, c), ch in np.ndenumerate(grid):
        if ch == "S":
            grid[r + 1, c] = "|"
        if ch == "^":
            grid[r, max(0, c - 1)] = grid[r, c + 1] = "|"

    for (r, c), ch in np.ndenumerate(grid):
        if ch == "|":
            sub_grid = grid[r + 1 : r + 2, c]
            sub_grid[sub_grid == "."] = "|"

    result = 0
    for (r, c), ch in np.ndenumerate(grid):
        if ch == "^" and grid[max(0, r - 1), c] == "|":
            result += 1
    return result


def main():
    lines = []
    with open("input.txt", "r") as f:
        lines = [l.strip() for l in f]

    print(solve_2(lines))


if __name__ == "__main__":
    main()
