#!/usr/bin/python3

import sys
from collections import defaultdict
import math

class Light:
    def __init__(self, id: int):
        self.id = id
        self.neighbors = set()
    def connect(self, light: Light):
        self.neighbors.add(light)
    def disconnect(self, light: Light):
        self.neighbors.remove(light)
    def disconnect_from_neighbors(self):
        for n in self.neighbors:
            n.disconnect(self)
        self.neighbors.clear()
    def is_corner(self):
        return len(self.neighbors) == 2
    def is_edge(self):
        return len(self.neighbors) == 3
    def is_interior(self):
        return len(self.neighbors) == 4
    def is_neighbor(self, light: Light):
        return light in self.neighbors
    def common_neighbor(self, light: Light):
        for neighbor in self.neighbors:
            if light.is_neighbor(neighbor) and self != neighbor:
                return neighbor
        return None
    def common_neighbors(self, light: Light):
        return self.neighbors & light.neighbors
    def __str__(self):
        return self.__repr__()
    def __repr__(self):
        return f"[{self.id}]"
    def __eq__(self, other):
        if not isinstance(other, Light):
            return NotImplemented
        return self.id == other.id
    def __hash__(self):
        return hash(self.id)

# Couldn't get defaultdict() to play nicely with above, so making this.
def add_light(id: int, lights: dict[int, Light]) -> Light:
    if id in lights:
        return lights[id]
    light = Light(id)
    lights[id] = light
    return light
    
def solve(fn: str) -> None:
    # 1. parse and create and connect all lights
    lights = dict() # id -> Light
    with open(fn) as f:
        for line in f.readlines():
            line = line.strip()
            light_str, neighbors_str = line.split('-')
            light = add_light(int(light_str), lights)
            for neighbor_str in neighbors_str.split(','):
                neighbor = add_light(int(neighbor_str), lights)
                light.connect(neighbor)
                neighbor.connect(light)
    # print(lights)
    # print(len(lights))
    # for light in lights.values():
    #     print(f"Light {light} has {len(light.neighbors)} neighbors")
    #     print(f"    {light.neighbors}")

    """
    Part 2:
    
    So... what do we know about lights?
    - corners have 2 neighbors
    - edges have 3 neighbors
    - interior nodes have 4 neighbors

    So now we have to piece together the jigsaw puzzle. We could probably approach
    it in a similar way as part 1?

    - locate a corner (2 neighbors)
    - follow lights out (3 neighbors) until another corner is found
      => this becomes one edge of the grid
    - do the same for the next 3 edges
    - from the edges work our way in? what does that look like?
      - we can keep track of pieces already placed so we don't add back
        - do we need to do this at the individual light level, or globally? let's see
          if it's okay to go globally
    """
    seen = set()
    rows = []
    row = []

    corner = None
    for light in lights.values():
        if light.is_corner():
            corner = light
            break
    row.append(corner)
    seen.add(corner)

    prev_light = corner
    next_light = next(iter(corner.neighbors))
    while True:
        row.append(next_light)
        seen.add(next_light)
        if next_light.is_corner():
            break
        # find the other edge light that is not prev_light
        for next_light_neighbor in next_light.neighbors:
            if next_light_neighbor.is_corner() or (next_light_neighbor.is_edge() and next_light_neighbor != prev_light):
                prev_light = next_light
                next_light = next_light_neighbor
                break

    rows.append(row)
    rows.extend([[None for col in range(len(row))] for r in range(len(row) - 1)])

    # solve row 2

    for n in rows[0][0].neighbors:
        if n != rows[0][1]:
            rows[1][0] = n
            break

    row_idx = 1 # solving for row
    top_idx = 1
    while top_idx < len(rows):
        top = rows[row_idx - 1][top_idx]
        left = rows[row_idx][top_idx - 1]
        known_common = rows[row_idx - 1][top_idx - 1]
        target = next(iter(top.common_neighbors(left) - {known_common}))
        rows[row_idx][top_idx] = target
        top_idx += 1

    # solve for row 3 and above - it probably can work for row 1 as well
    row_idx = 2
    while row_idx < len(rows):
        # find first in row by looking at first in previous row and its siblings
        prev_row_first = rows[row_idx - 1][0]
        for n in prev_row_first.neighbors:
            if (prev_row_first.is_edge() and n != rows[row_idx - 1][1] and n != rows[row_idx - 2][0]) or \
               (prev_row_first.is_corner() and n != rows[row_idx - 1][1]):
                rows[row_idx][0] = n
                break
        top_idx = 1
        while top_idx < len(rows):
            top = rows[row_idx - 1][top_idx]
            left = rows[row_idx][top_idx - 1]
            known_common = rows[row_idx - 1][top_idx - 1]
            target = next(iter(top.common_neighbors(left) - {known_common}))
            rows[row_idx][top_idx] = target
            top_idx += 1
        row_idx += 1
    print_rows(rows)
    transform(rows)

def print_rows(rows: list[list[Light]]):
    for row in rows:
        print(row)

def transform(rows: list[list[Light]]):
    for y in range(len(rows)):
        for x in range(len(rows)):
            if rows[y][x].id in {1, 2, 3, 2026}:
                print(f"{rows[y][x]} at coords {x},{y}")
    """
    [1] at coords 36,27
    [2] at coords 7,9
    [3] at coords 31,36
    [2026] at coords 14,10

    We want:
    The light with ID 1 goes at coordinates 47,30.
    The light with ID 2 goes at coordinates 29,59.
    The light with ID 3 goes at coordinates 56,35.

    Original relationships:
    1 -> 2 = [-29, -18]
    2 -> 3 = [24, 27]
    3 -> 1 = [5, -9]

    Desired relationships:
    1 -> 2 = [-18, 29]
    2 -> 3 = [27, -24]
    3 -> 1 = [-9, -5]

    Looks like a rotation and a flip: [x, y] -> [y, -x]
    And then a translation? Figure out from ID 1, flip, rotate, then translate

    To go from 27,-36 -> 47, 30 = [+20, +66]

    ID 2: 7,9 -> 9,-7 + (20,66) = 29,59
    ID 3: 31,36 -> 36,-31 + (20,66) = 56,35

    ID 2026: 14,10 -> 10,-14 + (20,66) = 30,52
    """

if __name__ == '__main__':
    fn = '06_input.txt'
    if len(sys.argv) > 1:
        fn = sys.argv[1]
    solve(fn) # 30,52
