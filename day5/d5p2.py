#!/usr/bin/env python3

# Need product, because permutations do not include repeats
from itertools import chain, product
from re import search

# Gemini concurrency assist
from concurrent.futures import ProcessPoolExecutor
import os
WORKERS = 4

screen = []
token_re_mapper = {
        r'\[(\d+)\]' : lambda val: lambda screen: screen.append(val),
        r'\[\*(\d+)\]' : lambda val: lambda screen: (newscreen := [d for d in str(int(''.join(screen) or 0) * int(val))], screen.clear(), screen.extend(newscreen)),
        r'\[/(\d+)\]' : lambda val: lambda screen: (newscreen := [d for d in str(int(''.join(screen) or 0) // int(val))], screen.clear(), screen.extend(newscreen)),
        r'\[(\d+)\-\>(\d+)\]' : lambda A, B: lambda screen: (newscreen := [c for c in (''.join(screen) or '0').replace(A, B)], screen.clear(), screen.extend(newscreen)),
        r'\[(oct)\]' : lambda: lambda screen: (newscreen := [c for c in f'{int(''.join(screen) or 0):o}'], screen.clear(), screen.extend(newscreen)),
        r'\[(bksp)\]' : lambda: lambda screen: (newscreen := screen[:-1], screen.clear(), screen.extend(newscreen)),
        }
executors = []

def tokenizer(rawdata):
    tokens = rawdata.strip().split()

    for token in tokens:
        for regex in token_re_mapper:
            if (match := search(regex, token)):
                print(f'Token found: {token} ---> {match}')
                if len(match.groups()) == 1:
                    match = match.group(1)
                    if match == 'oct':
                        executors.append((token, token_re_mapper[regex]()))
                    elif match == 'bksp':
                        executors.append((token, token_re_mapper[regex]()))
                    else:
                        executors.append((token, token_re_mapper[regex](match)))
                elif len(match.groups()) == 2:
                    executors.append((token, token_re_mapper[regex](match.group(1), match.group(2))))

    print(tokens)

tokenizer(open('d5.test').read())

# Change upper range to 4 to solve Day 1
#program_permutations = chain.from_iterable(product(executors, repeat=r) for r in range(1,12))

# Set for unique values we can reach
#values = set()
#for program in program_permutations:
#    screen = ['0']
#    for op in program:
#        backup = screen[:]
#        op[1](screen)
#        if len(screen) > 4:
#            screen = backup
#    values.add(int(''.join(screen) or 0))

# Gemini concurrency helper
def run_branch(first_idx):
    vals = set()
    first = (executors[first_idx],)
    for r in range(0, 13):  # 1 + 0..10 = lengths 1..11
        for rest in product(executors, repeat=r):
            screen = ['0']
            for op in first + rest:
                backup = screen[:]
                op[1](screen)
                if len(screen) > 4:
                    screen = backup
            vals.add(int(''.join(screen) or 0))
    return vals

# Gemini concurrency
if __name__ == '__main__':
    values = set()
    with ProcessPoolExecutor(max_workers=WORKERS) as pool:
        values = set().union(*pool.map(run_branch, range(len(executors))))
    print(f'Sum of program permutation values: {sum(values)}')
