#!/usr/bin/env python3

from collections import Counter
# pick r first if it exists, then farthest from r then continue that color, then farthest from that...

mapper = { 'r' : 0, 'o' : 1, 'y' : 2, 'g' : 3, 'b' : 4, 'v' : 5 }
maxdistance = {'r':  'v', 'v' : 'b', 'b' : 'g', 'g' : 'y', 'y' : 'o', 'o' : 'r'}

def distance(color):
    global position
    dist = 0
    if mapper[color] > mapper[position]:
        dist = mapper[color] - mapper[position]
        print(f'1 Moving from {position} to {color}, dist={dist}')
    else:
        dist = mapper['v'] - mapper[position] + 1
        dist += mapper[color]
        print(f'2 Moving from {position} to {color}, dist={dist}')
    position = color
    return dist


position = 'r'
program = [c for c in open('d2.input').read().strip()]
print(program)
c = Counter(program)
totaldist = 0
target = position

while c:
    for color in range(c[target]):
        totaldist += distance(target)
    del c[target]
    target = maxdistance[target]

print(totaldist)
