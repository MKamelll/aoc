import math


def solve_2(lines: list[str]) -> int:
    return 0


def distance_between_2_boxes(
    box1: tuple[int, int, int], box2: tuple[int, int, int]
) -> float:
    return math.sqrt(
        (box1[0] - box2[0]) ** 2 + (box1[1] - box2[1]) ** 2 + (box1[2] - box2[2]) ** 2
    )


def solve_1(lines: list[str]) -> int:
    boxes = []
    for line in lines:
        box = line.split(",")
        boxes.append((int(box[0]), int(box[1]), int(box[2])))
    nearest: list[list[tuple[int, int, int]]] = []
    for i, b in enumerate(boxes):
        shortest = float("inf")
        shortest_box = b
        nearest.append([b])
        for j, bb in enumerate(boxes):
            if bb == b:
                continue
            dis = distance_between_2_boxes(boxes[i], boxes[j])
            if dis < shortest:
                shortest = dis
                shortest_box = bb
        nearest[i].append(shortest_box)
    print(nearest)
    return 0


def main():
    lines = []
    with open("test.txt", "r") as f:
        lines = [l.strip() for l in f]

    print(solve_1(lines))


if __name__ == "__main__":
    main()
