#!/usr/bin/python
# AOC_SESSION: 53616c7465645f5fb47820b4a787d59248ee62eaf0e3e6bbc036b6edfe69f72b7abf06fe28de22a30e9d615f7612a7b80933be9a14d157ffc8d591636b136c9c
from aocd import data

import math
from collections import Counter


EXAMPLE = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""


def lines(input_data):
    return input_data.split('\n')

def part1(input_data):
    ctr = Counter(lines(input_data))
    common = ctr.most_common()
    return int(common[0][0]) * int(common[1][0]) * int(common[2][0])


def part2(input_data):
    ctr = Counter(lines(input_data))
    common = ctr.most_common()
    return int(common[-1][0]) * int(common[-2][0]) * int(common[-3][0])
     

if __name__ == '__main__':
    print(f'Day 1: Part 1 {part1(EXAMPLE)}')
    print(f'Day 1: Part 2 {part2(EXAMPLE)}')
    print(f'Day 1: Part 1 {part1(data)}')
    print(f'Day 1: Part 2 {part2(data)}')
