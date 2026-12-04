#!/usr/bin/env python3

# Start with 1 instr, see if all letters covered, then 2, then 3, etc.
# Need to ensure the pattern repeats and all fixed letters are covered in the
# instructions or ?

# So a window, and repeat the window see if ? cover other letters, replace ?
# in window and repeat

from itertools import cycle

barcodes = open('d4.input').readlines()
totals = []

for barcode in barcodes:
    barcode = barcode.strip()
    print(f'Working on {barcode}')

    # Gemini helped identify an off-by-one here, the algorithm was correct
    for wlen in range(1,len(barcode) + 1):
        minwin = list(barcode[:wlen])
        print(f'minwin = {minwin}')

        start = 0
        foundmin = False
        while not foundmin and start + wlen <= len(barcode):
            foundmin = True
            for i, (c1,c2) in enumerate(zip(barcode, cycle(minwin))):
                c2 = minwin[i % len(minwin)]
                print(f'c2={c2}, c1={c1}')
                if c1 == '?': continue
                if c2 != c1 and c2 == '?':
                    minwin[i % len(minwin)] = c1
                elif c2 != c1 and c2 != '?':
                    print(f'Breaking, foundmin False')
                    foundmin = False
                    break

            start += wlen
            print(f'Looping: {foundmin}, {start}, {wlen}, len(barcode)')
            if foundmin:
                totals.append(wlen)
                break
        if foundmin:
            print(f'minwin={minwin}')
            break

print(f'Totals = {totals}, sum = {sum(totals)}')
