original = [[1, 2], [3,0]]


rotated = list(zip(*original[::-1]))

print(rotated)