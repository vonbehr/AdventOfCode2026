from itertools import product

example_input = [9, "*9", "/2", "1->9", "oct", "bksp"]
puzzle_input = ["oct", "0->7", "1->9", "bksp", "*9", "/2", 4, 9, "*8"]

def get_combinations(input, n):
    combinations = list(product(input, repeat=n))
    return combinations

def calc_value(value, command):
    if type(command) == int:
        if value == 0:
            value = command
        else:
            old_value = value
            value = int(str(value) + str(command))
            if value > 9999:
                value = old_value

    elif command.startswith("*"):
        old_value = value
        value = int(value * int(command[1]))
        if value > 9999:
            value = old_value

    elif command.startswith("/"):
        value = int(value // int(command[1]))

    elif "->" in command:
        A = command[0]
        B = command[3]
        old_value = value
        value = int(str(value).replace(A, B))
        if value > 9999:
            value = old_value

    elif command == "oct":
        old_value = value
        value = int(oct(value)[2:])
        if value > 9999:
            value = old_value

    elif command == "bksp":
        if len(str(value)) == 1:
            value = 0
        else:
            value = int(str(value)[:-1])

    return value

seen = {0}
todo = [0]

while len(todo) > 0:
    todo_value = todo.pop()
    for command in puzzle_input:
        value = calc_value(todo_value, command)
        if value in seen:
            continue
        else:
            todo.append(value)
            seen.add(value)

# print(set(result))
print(sum(seen))