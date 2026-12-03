#!/usr/bin/env python3

from glob import glob

# Loop x,y coordinates.  If a tree, loop through all other 3 square coordinates
# until edge of map encountered.  Count squares.  Going in positive direction
# should not double count squares.
def find_squares(grid):
    squares = set()
    sidemax = max(len(grid), len(grid[0]))

    for sidelen in range(1, sidemax):
        for x in range(len(grid[0])):
            for y in range(len(grid)):
                if y + sidelen < len(grid) and \
                   x + sidelen < len(grid[0]):

                    if grid[y][x] == '#' and \
                       grid[y+sidelen][x] == '#' and \
                       grid[y][x+sidelen] == '#' and \
                       grid[y+sidelen][x+sidelen] == '#':
                           squares.add(tuple(sorted(((y, x), (y + sidelen, x), (y, x + sidelen), (y + sidelen, x + sidelen)))))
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
