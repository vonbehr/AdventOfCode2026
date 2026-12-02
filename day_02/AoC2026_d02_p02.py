FILE = 'puzzle_input.txt'
with open(FILE, 'rt') as file:
    program = file.read()

r_count = program.count("r")
o_count = program.count("o")
y_count = program.count("y")
g_count = program.count("g")
b_count = program.count("b")
v_count = program.count("v")

result = (r_count * 6) + ((v_count - 1) * 6 + 5) + ((b_count - 1) * 6 + 5) + ((g_count - 1) * 6 + 5) + + ((y_count - 1) * 6 + 5) + ((o_count - 1) * 6 + 5)

print(result)
