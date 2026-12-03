#!/usr/bin/python
# AOC_SESSION: 53616c7465645f5f363b4a57ce0343b9d63abecac78165ff4bf4ef272149008a22a075dcb520ddbb77c4d956b17bad6cbedde3d42c2022f1f4cf68ceb5935a67

from aocd import data
from collections import defaultdict


EXAMPLE = """.......S.......
...............
.......^.......
...............
......^.^......
...............
.....^.^.^.....
...............
....^.^...^....
...............
...^.^...^.^...
...............
..^...^.....^..
...............
.^.^.^.^.^...^.
..............."""


def main(input_data):
    lines = [list(line) for line in input_data.split("\n")]

    splitters = []
    for x in range(len(lines)):
        for y in range(len(lines[0])):
            if lines[x][y] == "S":
                start = (x,y)
            elif lines[x][y] == "^":
                splitters.append((x, y))

    num_splits = 0

    beams_weights = defaultdict(int)
    beams_weights[start[1]] = 1
    print(beams_weights)

    for i in range(1, len(lines)):
        b_idxes = sorted(beams_weights.keys())
        for b in b_idxes:
            if (i, b) in splitters and beams_weights[b] > 0:
                num_splits += 1
                left, right = b-1, b+1
                if left >= 0:
                    beams_weights[left] += beams_weights[b]
                if right < len(lines[0]):
                    beams_weights[right] += beams_weights[b]
                beams_weights[b] = 0

    # print_paths(input_data, start, splitters, seen)
    return num_splits, sum(beams_weights.values())


def print_paths(input_data, start, splitters, beams):
    lines = [list(line) for line in input_data.split("\n")]
    for x in range(len(lines)):
        line = ""
        for y in range(len(lines[0])):
            if (x,y) == start:
                line += "S"
            elif (x,y) in splitters:
                line += "^"
            elif (x,y) in beams:
                line += "|"
            else:
                line += "."
        print(line)


if __name__ == '__main__':
    print(f'Part 1 {main(EXAMPLE)}')
    print(f'Part 1 {main(data)}')
