#!/usr/bin/python3

import re
import sys
from typing import Generator

"""
Discussion:

###############################################################################
Instructions have to be valid from the start of the barcode, so we pick off
substrings with some number of colors from the start of the barcode and test
if we can repeat it all the way to the end of the barcode.

'rgbrgbrgbr'
first try 'r' => can only get through the first chunk in barcode
next try 'rg' => can only get through the first chunk in barcode
next try 'rgb' => can get through all chunks in barcode

REGEX:
- loop through instruction size
- create regex
- test if regex matches all the way through
- need to create regexes in both directions?

TWO POINTERS:
- one pointer looping through chunk
- one pointer looping through barcode
- test colors at each point
- ? matches anything
- ** BUT ? can only be a single color in a pass, so once it's established then can't change it

CHUNKING?
- with increasing chunk size
  - chunk barcode into chunks of chunk_size (pad the last chunk with '?')
  - for i in range(chunk_size)
    - gather all chars in chunks at position i into a set
    - if the set has '?' and is size 2, we're okay
    - if the set has no '?' and is size 1, we're okay
    - otherwise we're not okay
  - if we get through all chars in chunks with matches, this chunk size wins

For Part 2:
- first attempt is to just join all barcodes into one long-ass string and see if it matches
  (what's probably going to happen is that it's going to choke on computational complexity)
- Hey, it works!
"""

def solve(fn: str) -> None:
    tmp_barcodes = []
    with open(fn) as f:
        for line in f.readlines():
            tmp_barcodes.append(line.strip())

    barcodes = [ ''.join(tmp_barcodes) ]

    sum_instruction_sizes = 0
    for barcode in barcodes:
        min_instruction_size = find_minimum_instruction_size(barcode)
        print(f"{barcode} = {min_instruction_size}")
        sum_instruction_sizes += min_instruction_size
    print(sum_instruction_sizes)

def find_minimum_instruction_size(barcode: str) -> int:
    for chunk_size in range(1, len(barcode)):
        # chunk the barcode in to chunk_size length strings, padding as needed
        chunks = list(generate_chunks(barcode, chunk_size))
        # print(chunks)
        all_slices_okay = True
        for i in range(chunk_size):
            slc = set()
            for chunk in chunks:
                slc.add(chunk[i])
            if '?' in slc and len(slc) <= 2:
                # we're good
                continue
            elif '?' not in slc and len(slc) == 1:
                # we're also good
                continue
            else:
                # we're not good
                all_slices_okay = False
                break
        if all_slices_okay:
            return chunk_size
    return len(barcode)

def generate_chunks(barcode: str, sz: int) -> Generator[str, None, None]:
    padded_barcode = barcode.ljust(len(barcode) + (sz - (len(barcode) % sz)), '?')
    for i in range(0, len(padded_barcode), sz):
        yield padded_barcode[i:i + sz]
        
if __name__ == '__main__':
    fn = '04_input.txt'
    if len(sys.argv) > 1:
        fn = sys.argv[1]
    solve(fn) # 1591
