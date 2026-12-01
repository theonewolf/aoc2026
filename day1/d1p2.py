#!/usr/bin/env python3

from collections import Counter
from functools import reduce

c = Counter(int(l) for l in open('d1.input').readlines())
print(reduce(lambda acc, curr: acc * curr[0], c.most_common()[-3:], 1))
