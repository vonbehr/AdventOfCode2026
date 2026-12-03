import itertools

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
    # check if diagonal
    if combination[0][1] - combination[0][0] == combination[1][1] - combination[1][0]:
        # print(combination)

        corner_3 = (combination[0][0], combination[1][1])
        corner_4 = (combination[1][0], combination[0][1])
        if corner_3 in tree_positions:
            if corner_4 in tree_positions:
                squares +=1

print(squares)
