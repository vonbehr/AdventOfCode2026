import itertools
import numpy as np

FILE = 'puzzle_input.txt'

# read input as list of lists
with open(FILE, "r") as f:
    tree_grid = [[y for y in line] for line in f.read().splitlines()]

# list for tree positions per row
trees_per_row = []

# add tree positions per row to list
for row in tree_grid:
    trees_per_row.append([i for i, e in enumerate(row) if e == "#"])
# print(trees_per_row)

tree_positions = set()

# add all positions of trees as tuples to set
for i, row in enumerate(trees_per_row):
    for tree in row:
        tree_positions.add((tree, i))

squares = 0

for combination in itertools.combinations(tree_positions, 2):

    x1, y1 = combination[0]
    x2, y2 = combination[1]
    dx, dy = x2 - x1, y2 - y1

    for perp_dir in [(-dy, dx), (dy, -dx)]:
        px, py = perp_dir
        corner_3 = (x2 + px, y2 + py)
        corner_4 = (x1 + px, y1 + py)
        if corner_3 in tree_positions and corner_4 in tree_positions:
            squares += 1

print(squares/4)