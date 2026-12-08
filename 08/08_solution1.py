#!/usr/bin/python3

import sys

"""
###############################################################################
Part 1 Discussion

Let's just try to follow the algorithm and extend the seed until there are
enough characters to be able to read the password.

Sample input to parse:

Seed: abcde
Password start: 60
Password length: 8
"""
def solve(fn):
    seed = None
    pw_start = None
    pw_len = None
    with open(fn) as f:
        for line in f.readlines():
            k, v = line.strip().split(': ', 2)
            if k == 'Seed':
                seed = v
            elif k == 'Password start':
                pw_start = int(v)
            elif k == 'Password length':
                pw_len = int(v)
    print(f"seed={seed} | pw_start={pw_start} | pw_len={pw_len}")

    get_password(seed, pw_start, pw_len)

def get_password(seed: str, pw_start: int, pw_len: int) -> None:
    # need at least pw_start + pw_len chars of extended seed in order to be
    # able to read the password
    target_len = pw_start + pw_len
    chars = [c for c in seed]

    print(chars)

    n = 1
    while len(chars) < target_len:
        chars.extend(reversed(chars[n-1:n+n-1]))
        n += 1

    print(chars)
    print(''.join(chars[pw_start - 1:pw_start + pw_len - 1]))

if __name__ == '__main__':
    fn = '08_input.txt'
    if len(sys.argv) > 1:
        fn = sys.argv[1]
    solve(fn) # vvbgdvckbqrdkvcq
