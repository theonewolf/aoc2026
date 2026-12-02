#!/usr/bin/env python3

mapper = { 'r' : 0, 'o' : 1, 'y' : 2, 'g' : 3, 'b' : 4, 'v' : 5 }
position = 'r'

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

program = [c for c in open('d2.test').read().strip()]
print(program)
print(sum([distance(c) for c in program]))

position = 'r'
program = [c for c in open('d2.test1').read().strip()]
print(program)
print(sum([distance(c) for c in program]))

position = 'r'
program = [c for c in open('d2.test2').read().strip()]
print(program)
print(sum([distance(c) for c in program]))

position = 'r'
program = [c for c in open('d2.test3').read().strip()]
print(program)
print(sum([distance(c) for c in program]))

position = 'r'
program = [c for c in open('d2.input').read().strip()]
print(program)
print(sum([distance(c) for c in program]))
