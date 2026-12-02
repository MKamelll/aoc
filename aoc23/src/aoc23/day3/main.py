from curses.ascii import isdigit
import math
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


def solve_2(lines: list[str]) -> int:
    gears: dict[tuple[int, int], list[str]] = {}
    i = 0
    while i < len(lines):
        line = lines[i]
        j = 0
        taken: set[tuple[int, int]] = set()
        while j < len(line):
            c = line[j]
            if c == ".":
                j += 1
                continue
            if c == "*":
                idx = [
                    max(0, j - 1),
                    min(j + 1, len(line) - 1),
                    max(0, i - 1),
                    min(i + 1, len(lines) - 1),
                ]
                left = isdigit(lines[i][idx[0]])
                right = isdigit(lines[i][idx[1]])
                top = isdigit(lines[idx[2]][j])
                bottom = isdigit(lines[idx[3]][j])
                diagonal_1 = isdigit(lines[idx[2]][idx[0]])
                diagonal_2 = isdigit(lines[idx[3]][idx[0]])
                diagonal_3 = isdigit(lines[idx[2]][idx[1]])
                diagonal_4 = isdigit(lines[idx[3]][idx[1]])
                if left:
                    k = idx[0]
                    while k >= 0:
                        if not isdigit(line[k]):
                            break
                        k -= 1
                    if not (i, j) in gears:
                        gears[(i, j)] = []
                    if not (i, k + 1) in taken:
                        taken.add((i, k + 1))
                        gears[(i, j)].append(line[k + 1 : j])
                if right:
                    k = idx[1]
                    while k < len(line):
                        if not isdigit(line[k]):
                            break
                        k += 1
                    if not (i, j) in gears:
                        gears[(i, j)] = []
                    if not (i, k) in taken:
                        taken.add((i, k))
                        gears[(i, j)].append(line[j + 1 : k])
                if top:
                    prev = lines[idx[2]]
                    k, l = j, j
                    while k >= 0:
                        if not isdigit(prev[k]):
                            break
                        k -= 1
                    while l < len(prev):
                        if not isdigit(prev[l]):
                            break
                        l += 1
                    if not (i, j) in gears:
                        gears[(i, j)] = []
                    if not (idx[2], k + 1) in taken:
                        taken.add((idx[2], k + 1))
                        gears[(i, j)].append(prev[k + 1 : l])
                if bottom:
                    next = lines[idx[3]]
                    k, l = j, j
                    while k >= 0:
                        if not isdigit(next[k]):
                            break
                        k -= 1
                    while l < len(next):
                        if not isdigit(next[l]):
                            break
                        l += 1
                    if not (i, j) in gears:
                        gears[(i, j)] = []
                    if not (idx[3], k + 1) in taken:
                        taken.add((idx[3], k + 1))
                        gears[(i, j)].append(next[k + 1 : l])
                if diagonal_1:
                    slice = lines[idx[2]]
                    k, l = idx[0], idx[0]
                    while k >= 0:
                        if not isdigit(slice[k]):
                            break
                        k -= 1
                    while l < len(slice):
                        if not isdigit(slice[l]):
                            break
                        l += 1
                    if not (i, j) in gears:
                        gears[(i, j)] = []
                    if not (idx[2], k + 1) in taken:
                        taken.add((idx[2], k + 1))
                        gears[(i, j)].append(slice[k + 1 : l])
                if diagonal_2:
                    slice = lines[idx[3]]
                    k, l = idx[0], idx[0]
                    while k >= 0:
                        if not isdigit(slice[k]):
                            break
                        k -= 1
                    while l < len(slice):
                        if not isdigit(slice[l]):
                            break
                        l += 1
                    if not (i, j) in gears:
                        gears[(i, j)] = []
                    if not (idx[3], k + 1) in taken:
                        taken.add((idx[3], k + 1))
                        gears[(i, j)].append(slice[k + 1 : l])
                if diagonal_3:
                    slice = lines[idx[2]]
                    k, l = idx[1], idx[1]
                    while k >= 0:
                        if not isdigit(slice[k]):
                            break
                        k -= 1
                    while l < len(slice):
                        if not isdigit(slice[l]):
                            break
                        l += 1
                    if not (i, j) in gears:
                        gears[(i, j)] = []
                    if not (idx[2], k + 1) in taken:
                        taken.add((idx[2], k + 1))
                        gears[(i, j)].append(slice[k + 1 : l])
                if diagonal_4:
                    slice = lines[idx[3]]
                    k, l = idx[1], idx[1]
                    while k >= 0:
                        if not isdigit(slice[k]):
                            break
                        k -= 1
                    while l < len(slice):
                        if not isdigit(slice[l]):
                            break
                        l += 1
                    if not (i, j) in gears:
                        gears[(i, j)] = []
                    if not (idx[3], k + 1) in taken:
                        taken.add((idx[3], k + 1))
                        gears[(i, j)].append(slice[k + 1 : l])
            j += 1
        i += 1
    ratios = [math.prod([int(i) for i in j]) for j in gears.values() if len(j) == 2]
    return sum(ratios)


def main():
    with open("input.txt") as f:
        lines = [line.strip() for line in f.readlines()]
    print(solve_2(lines))


if __name__ == "__main__":
    main()
