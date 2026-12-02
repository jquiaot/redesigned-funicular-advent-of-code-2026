#!/usr/bin/python3

import sys

waypoints_str = 'roygbv'
waypoints = { ch: waypoints_str.index(ch) for ch in waypoints_str }

def solve(fn):
    program = ''
    with open(fn) as f:
        program = f.readline().strip()
    # print(program)

    total_distance = calc_distance('r', program[0])
    for idx in range(0, len(program) - 1):
        next_distance = calc_distance(program[idx], program[idx + 1])
        # print(next_distance)
        total_distance += next_distance

    print(total_distance)

def calc_distance(start: str, end: str):
    # waypoints are repeating, so to figure distance:
    # - get index of start and end
    # - if start == end, distance = 6 (or len(waypoints_str))
    # - if start < end, distance = end - start
    # - if start > end, distance = start + 6 - end
    start_idx = waypoints[start]
    end_idx = waypoints[end]
    if start_idx == end_idx:
        return 6
    if start_idx < end_idx:
        return end_idx - start_idx
    return end_idx + 6 - start_idx

if __name__ == '__main__':
    fn = '02_input.txt'
    if len(sys.argv) > 1:
        fn = sys.argv[1]
    solve(fn) # 3697
