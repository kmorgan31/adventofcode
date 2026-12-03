#!/usr/bin/python
# AOC_SESSION: 53616c7465645f5f363b4a57ce0343b9d63abecac78165ff4bf4ef272149008a22a075dcb520ddbb77c4d956b17bad6cbedde3d42c2022f1f4cf68ceb5935a67

from aocd import data

import bisect

from itertools import combinations


EXAMPLE = """7,1
11,1
11,7
9,7
9,5
2,5
2,3
7,3"""

def get_corners(input_data):
    return [list(map(int, line.split(","))) for line in input_data.split("\n")]

def get_edges(corners):
    coords = []
    for coord in range(len(points)-1):
        x1,y1 = points[coord]
        x2,y2 = points[coord+1]
        if x1 == x2:
            miny, maxy = min(y1,y2), max(y1,y2):
            coords += [[x1, y] for y in range(miny,maxy+1)]
        elif y1 == y2:
            minx, maxx = min(x1,x2), max(x1,x2):
            coords += [[x, y1] for x in range(minx,maxx+1)]
    return coords

def get_fill(edges)):
    coords = []
    x_coords = sorted(list(set([x for x, y in edges])))
    y_coords = sorted(list(set([y for x, y in edges])))

    for x1 in range(max(x_coords)):
        for y1 in range(max(y_coords))         


def main(input_data):
    corners = get_corners(input_data)
    edges = get_edges(corners)
    fill = get_fill(edges)

    max_area = 0
    for s,e in combinations(corners, 2):
        area = (abs(s[0]-e[0])+1) * (abs(s[1]-e[1])+1)
        max_area = max(max_area, area)
    return max_area

if __name__ == '__main__':
    print(f'Part 1 {main(EXAMPLE)}')
    print(f'Part 1 {main(data)}')
