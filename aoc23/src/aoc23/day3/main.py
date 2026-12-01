from curses.ascii import isdigit
from tkinter import W
from unicodedata import digit


def solve_1(lines: list[str]) -> int:
    nums = []
    i = 0
    while i < len(lines):
        line = lines[i]
        j = 0
        while j < len(line):
            c = line[j]
            if c == ".":
                j += 1
                continue
            if isdigit(c):
                idx = [
                    max(0, j - 1),
                    min(j + 1, len(line) - 1),
                    max(0, i - 1),
                    min(i + 1, len(lines) - 1),
                ]
                left = not isdigit(lines[i][idx[0]]) and not lines[i][idx[0]] == "."
                right = not isdigit(lines[i][idx[1]]) and not lines[i][idx[1]] == "."
                top = not isdigit(lines[idx[2]][j]) and not lines[idx[2]][j] == "."
                bottom = not isdigit(lines[idx[3]][j]) and not lines[idx[3]][j] == "."
                diagonal_1 = (
                    not isdigit(lines[idx[2]][idx[0]])
                    and not lines[idx[2]][idx[0]] == "."
                )
                diagonal_2 = (
                    not isdigit(lines[idx[3]][idx[0]])
                    and not lines[idx[3]][idx[0]] == "."
                )
                diagonal_3 = (
                    not isdigit(lines[idx[2]][idx[1]])
                    and not lines[idx[2]][idx[1]] == "."
                )
                diagonal_4 = (
                    not isdigit(lines[idx[3]][idx[1]])
                    and not lines[idx[3]][idx[1]] == "."
                )
                if (
                    left
                    or right
                    or top
                    or bottom
                    or diagonal_1
                    or diagonal_2
                    or diagonal_3
                    or diagonal_4
                ):
                    k, l = j, j
                    while k >= 0:
                        if not isdigit(line[k]) or line[k] == ".":
                            break
                        k -= 1
                    while l < len(line):
                        if not isdigit(line[l]) or line[l] == ".":
                            break
                        l += 1
                    j = max(0, l - 1)
                    nums.append(line[k + 1 : l])
            j += 1
        i += 1

    return sum([int(i) for i in nums])


def main():
    with open("input.txt") as f:
        lines = [line.strip() for line in f.readlines()]
    print(solve_1(lines))


if __name__ == "__main__":
    main()
