#!/usr/bin/env python3

# Read in graph data structure
# Choose a top-left node (having right and down exits)
# Central node is degree 4 equidistant from top, left, right, bottom
# So a degree 4 node that is side/2 depth into the graph

# Unique numbers indicate size of grid?  n x n numbers?
# So degree 4, n//2 depth?

from collections import defaultdict, deque
from math import sqrt

graph = defaultdict(set)

for line in open('d6.input'):
    gkey, gvalues = line.strip().split('-')
    gvalues = set(gvalues.split(','))
    for v in gvalues:
        graph[v].add(gkey)
    print(f'{gkey} -> {gvalues}')
    graph[gkey] |= gvalues

corners = [gkey for gkey, gvalues in graph.items() if len(gvalues) == 2]
nodes = len(graph)
sidelen = int(sqrt(nodes))
expected_depth = sidelen // 2

print(f'node count == {nodes}, side len == {sidelen}, expected depth == {expected_depth}')
print(f'{corners}')

def depth_bfs(graph, corner):
    start = corner
    visited = set(start)
    tovisit = deque([(start, 0)])
    distancenodes = set()

    while tovisit:
        nextnode, depth = tovisit.popleft()

        depth += 1
        for node in graph[nextnode]:
            if node in visited: continue
            if depth == sidelen - 1:
                distancenodes.add(node)
            visited.add(node)
            tovisit.append((node, depth))
    return distancenodes

print(depth_bfs(graph, corners[0]) & \
      depth_bfs(graph, corners[1]) & \
      depth_bfs(graph, corners[2]) & \
      depth_bfs(graph, corners[3]))
