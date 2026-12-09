#!/usr/bin/python3

import sys

def solve(fn: str):
    mainboard = []
    with open(fn) as f:
        for line in f.readlines():
            if line.strip() == '':
                continue
            mainboard.append([c for c in line.strip()])

    deduce_mainboard(mainboard)
    print_mainboard(mainboard)
    score_mainboard(mainboard)

def print_mainboard(mainboard: list[list[str]]):
    for r in mainboard:
        print(''.join(r))

def deduce_mainboard(mainboard: list[list[str]]):
    rules = [
        CornerRule(),
        HorizontalRule(),
        VerticalRule(),
        EffRule(),
        SevenRule(),
        JayRule(),
        EllRule()
    ]
    max_cols = len(mainboard[0])
    max_rows = len(mainboard)
    while True:
        changed = False
        for row in range(max_rows):
            for col in range(max_cols):
                if mainboard[row][col] == '.':
                    for rule in rules:
                        trace = rule.test(mainboard, max_rows, max_cols, row, col)
                        if trace is not None:
                            mainboard[row][col] = trace
                            changed = True
                            break
        if not changed:
            break

"""
| takes 2 microseconds to print.
- takes 3 microseconds to print.
F takes 5 microseconds to print.
7 takes 7 microseconds to print.
L takes 11 microseconds to print.
J takes 13 microseconds to print.
"""
scores = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
    '.': 0,
    '#': 0
}

def score_mainboard(mainboard: list[list[str]]):
    score = 0
    for row in range(len(mainboard)):
        for col in range(len(mainboard[0])):
            score += scores[mainboard[row][col]] * get_position_factor(row, col)
    print(score)

def get_position_factor(row: int, col: int) -> int:
    return 1 + row + (col * 1000)
    
# things that would stop traces from connecting to the trace in that direction
TOP_BLOCKERS = { '#', '-', 'L', 'J' }
BOTTOM_BLOCKERS = { '#', '-', 'F', '7' }
LEFT_BLOCKERS = { '#', '|', 'J', '7' }
RIGHT_BLOCKERS = { '#', '|', 'F', 'L' }

# things that a trace can definitively connect to in that direction
TOP_CONNECTORS = { '|', 'F', '7' }
BOTTOM_CONNECTORS = { '|', 'L', 'J' }
LEFT_CONNECTORS = { '-', 'L', 'F' }
RIGHT_CONNECTORS = { '-', '7', 'J' }

class Rule:
    def __init__(self):
        pass
    def test(self, mainboard: list[list[str]], max_rows: int, max_cols: int, row: int, col: int) -> str:
        pass

# corners - specialization of the individual elbow rules, so maybe just generalize those and not have this one?
class CornerRule(Rule):
    def __init__(self):
        pass
    def test(self, mainboard: list[list[str]], max_rows: int, max_cols: int, row: int, col: int) -> str:
        if col == 0:
            if row == 0:
                return 'F'
            elif row == max_rows-1:
                return 'L'
        elif col == max_cols-1:
            if row == 0:
                return '7'
            elif row == max_rows-1:
                return 'J'
        return None

# '-'
class HorizontalRule(Rule):
    def __init__(self):
        pass
    def test(self, mainboard: list[list[str]], max_rows: int, max_cols: int, row: int, col: int) -> str:
        # definitive connectors on left and right
        if col > 0 and col < max_cols - 1 and \
           mainboard[row][col-1] in LEFT_CONNECTORS and \
           mainboard[row][col+1] in RIGHT_CONNECTORS:
            return '-'
        # blockers on top and bottom and definitive connector on either left or right
        elif \
             (row == 0 or mainboard[row - 1][col] in TOP_BLOCKERS) and \
             (row == max_rows - 1 or mainboard[row + 1][col] in BOTTOM_BLOCKERS) and \
             ((col > 0 and mainboard[row][col-1] in LEFT_CONNECTORS | { '.' }) or \
              (col < max_cols - 1 and mainboard[row][col+1] in RIGHT_CONNECTORS | { '.' })):
            return '-'
        return None

class VerticalRule(Rule):
    def __init__(self):
        pass
    def test(self, mainboard: list[list[str]], max_rows: int, max_cols: int, row: int, col: int) -> str:
        if row > 0 and row < max_rows - 1 and \
           mainboard[row-1][col] in TOP_CONNECTORS and \
           mainboard[row+1][col] in BOTTOM_CONNECTORS:
            return '|'
        elif \
             (col == 0 or mainboard[row][col-1] in LEFT_BLOCKERS) and \
             (col == max_cols - 1 or mainboard[row][col+1] in RIGHT_BLOCKERS) and \
             ((row > 0 and mainboard[row-1][col] in TOP_CONNECTORS | { '.' }) or \
              (row < max_rows - 1 and mainboard[row+1][col] in BOTTOM_CONNECTORS | { '.' })):
            return '|'
        return None

class EffRule(Rule):
    def __init__(self):
        pass
    def test(self, mainboard: list[list[str]], max_rows: int, max_cols: int, row: int, col: int) -> str:
        # 'F' connects to right and bottom, and is blocked by left (or col == 0) and top (or row == 0)
        if \
           ((row < max_rows - 1 and mainboard[row+1][col] in BOTTOM_CONNECTORS) and \
            (col < max_cols - 1 and mainboard[row][col+1] in RIGHT_CONNECTORS)) or \
           ((row == 0 or mainboard[row-1][col] in TOP_BLOCKERS) and \
            (col == 0 or mainboard[row][col-1] in LEFT_BLOCKERS) and \
            (row < max_rows - 1 and mainboard[row+1][col] in BOTTOM_CONNECTORS | { '.' }) and \
            (col < max_cols - 1 and mainboard[row][col+1] in RIGHT_CONNECTORS | { '.' })):
            return 'F'
        return None

class SevenRule(Rule):
    def __init__(self):
        pass
    def test(self, mainboard: list[list[str]], max_rows: int, max_cols: int, row: int, col: int) -> str:
        # '7' connects to left and bottom, and is blocked by right (or col max_cols - 1) and top (or row == 0)
        if \
           ((row < max_rows - 1 and mainboard[row+1][col] in BOTTOM_CONNECTORS) and \
            (col > 0 and mainboard[row][col-1] in LEFT_CONNECTORS)) or \
            ((row == 0 or mainboard[row-1][col] in TOP_BLOCKERS) and \
             (col == max_cols - 1 or mainboard[row][col+1] in RIGHT_BLOCKERS) and \
             (row < max_rows - 1 and mainboard[row+1][col] in BOTTOM_CONNECTORS | { '.' }) and \
             (col > 0 and mainboard[row][col-1] in LEFT_CONNECTORS | { '.' })):
            return '7'
        return None

class JayRule(Rule):
    def __init__(self):
        pass
    def test(self, mainboard: list[list[str]], max_rows: int, max_cols: int, row: int, col: int) -> str:
        # 'J' connects to left and top, and is blocked by right (or col max_cols - 1) and bottom (or row == max_rows - 1)
        if \
           ((row > 0 and mainboard[row-1][col] in TOP_CONNECTORS) and \
            (col > 0 and mainboard[row][col-1] in LEFT_CONNECTORS)) or \
            ((row == max_rows - 1 or mainboard[row+1][col] in BOTTOM_BLOCKERS) and \
             (col == max_cols - 1 or mainboard[row][col+1] in RIGHT_BLOCKERS) and \
             (row > 0 and mainboard[row-1][col] in TOP_CONNECTORS | { '.' }) and \
             (col > 0 and mainboard[row][col-1] in LEFT_CONNECTORS | { '.' })):
            return 'J'
        return None

class EllRule(Rule):
    def __init__(self):
        pass
    def test(self, mainboard: list[list[str]], max_rows: int, max_cols: int, row: int, col: int) -> str:
        # 'L' connects to right and top, and is blocked by left (or col == 0) and bottom (or row == max_rows - 1)
        if \
           ((row > 0 and mainboard[row-1][col] in TOP_CONNECTORS) and \
            (col < max_cols - 1 and mainboard[row][col+1] in RIGHT_CONNECTORS)) or \
            ((row == max_rows - 1 or mainboard[row+1][col] in BOTTOM_BLOCKERS) and \
             (col == 0 or mainboard[row][col-1] in LEFT_BLOCKERS) and \
             (row > 0 and mainboard[row-1][col] in TOP_CONNECTORS | { '.' }) and \
             (col < max_cols - 1 and mainboard[row][col+1] in RIGHT_CONNECTORS | { '.' })):
            return 'L'
        return None

if __name__ == '__main__':
    fn = '09_input.txt'
    if len(sys.argv) > 1:
        fn = sys.argv[1]
    solve(fn)

# 4168965450 - too low
# 8033657479 - correct
