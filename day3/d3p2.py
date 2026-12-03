#!/usr/bin/env python3

from glob import glob

# Loop x,y coordinates.  If a tree, loop through all other 3 square coordinates
# until edge of map encountered.  Count squares.  Going in positive direction
# should not double count squares.

# Gemini Neon assisted on rotation logic update, I had bugs.
def find_squares(grid):
    squares = set()
    sidemax = max(len(grid), len(grid[0]))

    for sidelen in range(1, sidemax):
        for rotation in range(sidemax):
            for x in range(len(grid[0])):
                for y in range(len(grid)):
                    if y + sidelen + rotation < len(grid) and \
                       x + sidelen < len(grid[0]) and \
                       x - rotation >= 0:

                        if grid[y][x] == '#' and \
                           grid[y+sidelen][x-rotation] == '#' and \
                           grid[y+rotation][x+sidelen] == '#' and \
                           grid[y+sidelen+rotation][x+sidelen-rotation] == '#':
                               squares.add(tuple(sorted(((y, x), (y + sidelen, x - rotation), (y + rotation, x + sidelen), (y + sidelen + rotation, x + sidelen - rotation)))))
    print(f'Found squares: {squares}')
    return squares

pattern = 'd3.*'
for datafile in glob(pattern):
    print(f'Processing: {datafile}')
    grid = []
    with open(datafile) as fd:
        rawgrid = fd.readlines()
        for line in rawgrid:
            grid.append([c for c in line.strip()])

    print(f'The grid: {grid}')

    print(f'Squares found: {len(find_squares(grid))}')
