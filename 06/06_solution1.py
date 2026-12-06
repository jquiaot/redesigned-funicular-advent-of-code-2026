#!/usr/bin/python3

import sys
from collections import defaultdict

class Light:
    def __init__(self, id: int):
        self.id = id
        self.neighbors = dict()
    def connect(self, light: Light):
        self.neighbors[light.id] = light
    def disconnect(self, light: Light):
        self.neighbors.pop(light.id)
    def disconnect_from_neighbors(self):
        for n in self.neighbors.values():
            n.disconnect(self)
        self.neighbors.clear()
    def __str__(self):
        return self.__repr__()
    def __repr__(self):
        return f"Light[id={self.id}]"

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
    print(lights)
    print(len(lights))

    # for light in lights.values():
    #     print(f"Light {light.id} has {len(light.neighbors)} neighbors")

    """
    So... what do we know about lights?
    - corners have 2 neighbors
    - edges have 3 neighbors
    - interior nodes have 4 neighbors

    We could probably do the math to try to figure out centers of edges
    then work our way in, but I think keeping track of interior nodes
    is going to get confusing (and it's probably a part 2 thing).
    
    Peeling the onion:
    - do
      - group lights into 2, 3, and 4 neighbors
      - if 4 neighbor group has only one, we're done
      - otherwise
        - for all 2- and 3-neighbor lights, remove themselves from their neighbors
    """
    while True:
        twos = set()
        threes = set()
        fours = set()
        for light in lights.values():
            num_neighbors = len(light.neighbors)
            match num_neighbors:
                case 2:
                    twos.add(light)
                case 3:
                    threes.add(light)
                case 4:
                    fours.add(light)
        if len(fours) == 1:
            print(fours.pop().id)
            break
        else:
            print(f"fours has {len(fours)} lights")
            for light in twos:
                light.disconnect_from_neighbors()
            for light in threes:
                light.disconnect_from_neighbors()
    
if __name__ == '__main__':
    fn = '06_input.txt'
    if len(sys.argv) > 1:
        fn = sys.argv[1]
    solve(fn) # 1249

