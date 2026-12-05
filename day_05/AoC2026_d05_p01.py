from itertools import product

example_input = [9, "*9", "/2", "1->9", "oct", "bksp"]
puzzle_input = ["oct", "0->7", "1->9", "bksp", "*9", "/2", 4, 9, "*8"]

def get_combinations(input, n):
    combinations = list(product(input, repeat=n))
    return combinations

def calc_value(combination):
    value = 0

    for command in combination:
        if type(command) == int:
            if value == 0:
                value = command
            else:
                value = int(str(value) + str(command))

        elif command.startswith("*"):
            value = int(value * int(command[1]))

        elif command.startswith("/"):
            value = int(value // int(command[1]))

        elif "->" in command:
            A = command[0]
            B = command[3]
            value = int(str(value).replace(A, B))

        elif command == "oct":
            value = int(oct(value)[2:])
            # print(f"Oct: {value}")

        elif command == "bksp":
            if len(str(value)) == 1:
                value = 0
            else:
                value = int(str(value)[:-1])

    return value

result = []

combinations = get_combinations(puzzle_input, 3)

for combination in combinations:
    value = calc_value(combination)
    result.append(value)
        
# print(set(result))
print(sum(set(result)))