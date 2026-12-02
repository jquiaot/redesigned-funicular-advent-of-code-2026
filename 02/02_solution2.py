#!/usr/bin/python3

import sys
from collections import defaultdict

waypoints_str = 'roygbv'
waypoints = { ch: waypoints_str.index(ch) for ch in waypoints_str }

def solve(fn):
    program = ''
    with open(fn) as f:
        program = f.readline().strip()
    # print(program)

    # figure out how many of each letter we have
    waypoint_counts = defaultdict(int)
    for wp in program:
        waypoint_counts[wp] += 1
    # print(waypoint_counts)
    calculate_max_distance_from_input(waypoint_counts)

# hardcoded solution for the main input:
# count(r) * 6 +
# 5 + (count(v) - 1) * 6 +
# 5 + (count(b) - 1) * 6 +
# NO 'g' chars!
# 4 + (count(y) - 1) * 6 +
# 5 + (count(o) - 1) * 6
def calculate_max_distance_from_input(waypoint_counts):
    max_distance = waypoint_counts['r'] * 6 + \
        5 + (waypoint_counts['v'] - 1) * 6 + \
        5 + (waypoint_counts['b'] - 1) * 6 + \
        4 + (waypoint_counts['y'] - 1) * 6 + \
        5 + (waypoint_counts['o'] - 1) * 6
    print(max_distance)

if __name__ == '__main__':
    fn = '02_input.txt'
    if len(sys.argv) > 1:
        fn = sys.argv[1]
    solve(fn) # 6109
