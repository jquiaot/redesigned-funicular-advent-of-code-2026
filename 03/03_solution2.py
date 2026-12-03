#!/usr/bin/python3

import sys

"""
Discussion:

From part 1:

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

From part 2:

What does a rotation look like coordinate-wise?
- points (x0, y0), (x1, y1), (x2, y2), (x3, y3), if we arrange clockwise
- what are the relationships between the points
  (x0, y0) -> (x1, y1) where initially y0 = y1, then keep incrementing until when? until we're unable to make a square with the rotation

In array coordinate space:

start at y0,x0
pick x1 > x0 => y1=y0, x1 => generate square and check
increment y1 until y1 = max_rows => generate squares and if valid check (there will start to be points where the square cannot exist)
what do the other points look like?

calculate some dx and dy, and apply them to the coords to get the next point

y0,x0 => y1,x1 (+dy, +dx)
y1,x1 => y2,x2 (+dx, -dy)
y2,x2 => y3,x3 (-dy, -dx)
"""
def solve(fn: str) -> None:
    map = []
    with open(fn) as f:
        for line in f.readlines():
            map.append(line.strip())
    count_squares_with_rotations(map)

def count_squares_with_rotations(map: list[list[int]]) -> None:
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
    for y in range(num_rows):
        for x in range(num_cols):
            # short-circuit if current point is not a tree
            if f"{x}_{y}" not in trees:
                continue

            for x_prime in range(x + 1, num_cols):
                for y_prime in range(y, num_rows):
                    dx = x_prime - x
                    dy = y_prime - y

                    cur_square = mk_points_set_2(x, y, dx, dy, num_rows, num_cols)
                    # print(f"testing square {cur_square}")
                    if cur_square is not None and cur_square.issubset(trees):
                        num_squares += 1
    print(num_squares)

def is_valid_point(p: struct[int, int], max_rows: int, max_cols: int) -> bool:
    return p[0] >= 0 and p[1] >= 0 and p[0] < max_rows and p[1] < max_cols

def to_s(p: struct[int, int]) -> str:
    return f"{p[0]}_{p[1]}"

def mk_points_set_2(x: int, y: int, dx: int, dy: int, max_rows: int, max_cols: int) -> set[str]:
    p0 = (x, y)
    p1 = (p0[0] + dx, p0[1] + dy)
    p2 = (p1[0] - dy, p1[1] + dx)
    p3 = (p2[0] - dx, p2[1] - dy)

    if is_valid_point(p0, max_rows, max_cols) and is_valid_point(p1, max_rows, max_cols) and is_valid_point(p2, max_rows, max_cols) and is_valid_point(p3, max_rows, max_cols):
        return {
            to_s(p0),
            to_s(p1),
            to_s(p2),
            to_s(p3)
        }

if __name__ == '__main__':
    fn = '03_input.txt'
    if len(sys.argv) > 1:
        fn = sys.argv[1]
    solve(fn) # 1620
