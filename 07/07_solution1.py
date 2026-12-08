#!/usr/bin/python3

import sys

"""
Part 1 Discussion

Thinking of keeping a stack (list) of locations that contribute to
knowing a location, but don't have coordinates yet.

Example:

- start with empty stack
- push shovel first
- while stack isn't empty
  - pop stack
  - if location has coords, we're done
  - otherwise
    - try to calculate coords from instructions
    - if solvable
      - add location and coords to solved locations
    - if not solvable because another location doesn't have coords
      - push those unknown locations in stack
        - if already in stack? does this happen? probably, so need to maintain what is in stack or check stack
          before adding
          - if maintain what is in stack, need to maintain counts
          - does it matter though? if already computed, when we see it again we'll just skip it
- look at solved locations for shovel

How to represent instructions?

"at <coords>" => easy, we're done, add to coords dict
"between X and Y" => store "between", "X", "Y"
"<offset> from X" => store "offset", "X", "offset value"

"""
def solve(fn: str):
    location_to_instruction = dict() # name -> instruction and parameters
    location_to_coordinate = dict() # name -> coords array
    with open(fn) as f:
        for line in f.readlines():
            location, instruction = line.strip().split(" is ")
            location_to_instruction[location] = get_instruction(instruction)
    print(location_to_instruction)

    stk = ['SHOVEL']
    while len(stk) > 0:
        location = stk.pop()
        if location in location_to_coordinate:
            print(f"HEY WE ALREADY KNOWN {location} COORDINATES")
            continue
        instruction = location_to_instruction[location]
        if instruction[0] == 'at':
            location_to_coordinate[location] = instruction[1]
        elif instruction[0] == 'offset':
            # if we know the target's coords we know this location's coords
            if instruction[1] in location_to_coordinate:
                target_coordinate = location_to_coordinate[instruction[1]]
                location_coordinate = [
                    target_coordinate[0] + instruction[2][0],
                    target_coordinate[1] + instruction[2][1]
                ]
                location_to_coordinate[location] = location_coordinate
            else:
                # we don't know target's coords, so we gotta push everything in the stack
                stk.append(location)
                stk.append(instruction[1])
        elif instruction[0] == 'between':
            a_location, b_location = instruction[1], instruction[2]
            if a_location in location_to_coordinate:
                if b_location in location_to_coordinate:
                    # we know both a and b, so we can compute this location
                    a = location_to_coordinate[a_location]
                    b = location_to_coordinate[b_location]
                    location_coords = [
                        int((a[0] + b[0]) / 2),
                        int((a[1] + b[1]) / 2)
                    ]
                    location_to_coordinate[location] = location_coords
                else:
                    # we don't know b's location so we need to push it to stack
                    stk.append(location)
                    stk.append(b_location)
            elif b_location in location_to_coordinate:
                # we don't know a's location but we know b's location, so push a to stack
                stk.append(location)
                stk.append(a_location)
            else:
                # we don't know either a or b location, push both
                stk.append(location)
                stk.append(a_location)
                stk.append(b_location)
    print(location_to_coordinate['SHOVEL'])
    print(','.join([str(i) for i in location_to_coordinate['SHOVEL']]))

def get_instruction(s: str):
    # returns a tuple with the instruction information
    parts = s.split()
    if parts[0] == "at":
        # ('at', [123,456])
        return ("at", [int(x) for x in parts[1].split(',')])
    elif parts[0] == "between":
        # ('between', 'X', 'Y')
        return ("between", parts[1], parts[3])
    else:
        # ('offset', 'X', [-2,8])
        return ("offset", parts[2], [int(x) for x in parts[0].split(',')])

if __name__ == '__main__':
    fn = '07_input.txt'
    if len(sys.argv) > 1:
        fn = sys.argv[1]
    solve(fn) # 19379,10762
