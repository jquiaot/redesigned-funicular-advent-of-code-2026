#!/usr/bin/python3

import sys
from collections import defaultdict

def solve(fn):
    # naive solution - store part IDs and counts in dict, then sort by count
    parts_and_counts = defaultdict(int)
    with open(fn) as f:
        for line in f.readlines():
            part_id = line.strip()
            parts_and_counts[part_id] += 1
    # print(f"{parts_and_counts}")
    sorted_parts = sorted(parts_and_counts.items(), key = lambda item: item[1], reverse = False)
    # print(f"{sorted_parts}")
    print(int(sorted_parts[0][0]) * int(sorted_parts[1][0]) * int(sorted_parts[2][0]))
    # 284762202

if __name__ == '__main__':
    fn = '01_input.txt'
    if len(sys.argv) > 1:
        fn = sys.argv[1]
    solve(fn)
