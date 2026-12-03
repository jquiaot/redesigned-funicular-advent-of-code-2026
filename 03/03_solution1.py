#!/usr/bin/python3

import sys

"""
Discussion:

What does a square look like coordinate-wise?
- points (x0, y0), (x0, y1), (x1, y1), (x1, y0), ALSO x0 - y0 = x1 - y1
- e.g. (0,0), (1,0), (1,1), (0,1)
- e.g. (5, 8), (5, 11), (8, 11), (8, 8)

What's an approach we can take here?
- Create a set of all coordinates "x_y" that are trees
- For each starting point x, y
  - Calculate all the squares that can be made from that point
  - See if the coords for the square points are in the trees set
  - If yes, count the square
"""
def solve(fn):
    map = []
    with open(fn) as f:
        for line in f.readlines():
            map.append(line.strip())
    # print(map)
    # print(len(map))
    # print(len(map[0]))

    count_squares(map)

def count_squares(map: list[list[int]]) -> None:
    num_rows = len(map)
    num_cols = len(map[0])

    # create a set of tree coordinates
    trees = set()
    for y in range(num_rows):
        for x in range(num_cols):
            if map[y][x] == '#':
                trees.add(f"{x}_{y}")
    # print(trees)

    num_squares = 0

    # go through each point in the map
    for y in range(num_rows):
        for x in range(num_cols):
            # if the current point isn't even a tree, continue
            if f"{x}_{y}" not in trees:
                continue

            # maximum square length we can make is min(num_rows - y, num_cols - x)
            max_len = min(num_rows - y - 1, num_cols - x - 1)
            # print(f"at {x},{y} max_len={max_len}")

            # if we can't make any square, continue
            if max_len <= 0:
                continue
            for l in range(1, max_len + 1):
                # calculate the points to make a square from x, y, and length l
                x0 = x
                y0 = y
                x1 = x + l
                y1 = y + l
                points = mk_points_set(x0, y0, x1, y1)
                if points.issubset(trees):
                    # print(f"points {points} make a square")
                    num_squares += 1

    print(num_squares)

# Makes a set of all the points of this square so we can check against tree set.
def mk_points_set(x0: int, y0: int, x1: int, y1: int) -> set[str]:
    return { f"{x0}_{y0}", f"{x0}_{y1}", f"{x1}_{y1}", f"{x1}_{y0}" }

if __name__ == '__main__':
    fn = '03_input.txt'
    if len(sys.argv) > 1:
        fn = sys.argv[1]
    solve(fn) # 334
