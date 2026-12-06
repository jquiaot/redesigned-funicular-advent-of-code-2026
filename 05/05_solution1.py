#!/usr/bin/python3

import sys
import math

"""
Discussion:

Sample buttons:

[9] [*9] [/2] [1->9] [oct] [bksp]

So what's my button representation? Operation and optional value. We can do some sort of
class representation of this.

[<num>] - append <num> to the right
[*<num>] - multiple value by <num>
[/<num>] - divide value by <num>
[<num1>-><num2>] - replace instances of <num1> with <num2>
[oct] - convert value from current (decimal) form to octal form
[bksp] - truncate/cut the rightmost character; if truncating a 1-character number, then it's 0
       - is that the same as divide by 10 with no remainder? yes?
"""
class Button:
    def __init__(self):
        pass
    def eval(self, value: int) -> int:
        pass

class AppendButton(Button):
    def __init__(self, n: int):
        self.n = n
    def eval(self, value: int) -> int:
        return (value * 10) + self.n

class MultiplyButton(Button):
    def __init__(self, n: int):
        self.n = n
    def eval(self, value: int) -> int:
        return value * self.n

class DivideButton(Button):
    def __init__(self, n: int):
        self.n = n
    def eval(self, value: int) -> int:
        return int(math.floor(value / self.n))

class ReplaceButton(Button):
    def __init__(self, a: int, b: int):
        self.a = str(a)
        self.b = str(b)
    def eval(self, value: int) -> int:
        return int(str(value).replace(self.a, self.b))

class OctalButton(Button):
    def __init__(self):
        pass
    def eval(self, value: int) -> int:
        return int(str(oct(value))[2:])

class BackspaceButton(Button):
    def __init__(self):
        pass
    def eval(self, value: int) -> int:
        return value // 10

# We need the noop button to try to account for not pressing a button - instead
# of building in logic to iterate on 1, 2, and 3 buttons, we simply introduce
# the possiblity of doing nothing.
class NoopButton(Button):
    def __init__(self):
        pass
    def eval(self, value: int) -> int:
        return value

###############################################################################
    
def solve(fn: str) -> None:
    buttons = []
    with open(fn) as f:
        for line in f.readlines():
            buttons.extend(get_buttons(line.strip()))
    buttons.append(NoopButton())
    # print(buttons)

    numbers_reached = set()

    for i in range(len(buttons)):
        for j in range(len(buttons)):
            for k in range(len(buttons)):
                value = 0
                value = buttons[i].eval(value)
                value = buttons[j].eval(value)
                value = buttons[k].eval(value)
                numbers_reached.add(value)
    print(sorted(numbers_reached))
    print(sum(numbers_reached))

def get_buttons(buttons_str: str) -> list[Button]:
    buttons = []
    parts = buttons_str.split(' ')
    for button_str in parts:
        if button_str == '[oct]':
            buttons.append(OctalButton())
        elif button_str == '[bksp]':
            buttons.append(BackspaceButton())
        elif button_str[1] == '*':
            buttons.append(MultiplyButton(int(button_str[2:-1])))
        elif button_str[1] == '/':
            buttons.append(DivideButton(int(button_str[2:-1])))
        elif '->' in button_str:
            idx = button_str.index('->')
            buttons.append(ReplaceButton(int(button_str[1:idx]),
                                         int(button_str[idx+2:-1])))
        else:
            buttons.append(AppendButton(int(button_str[1:-1])))
    return buttons

if __name__ == '__main__':
    fn = '05_input.txt'
    if len(sys.argv) > 1:
        fn = sys.argv[1]
    solve(fn) # 19034
