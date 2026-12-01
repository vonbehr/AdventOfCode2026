
high01 = 0
high02 = 0
high03 = 0

FILE = 'example_input.txt'

with open(FILE, 'rt') as file:
    while line := file.readline().strip():
        try:
            number = int(line)
        except ValueError:
            print("Error")
        else:
            # print(line.strip())
            if number >= high01:
                high01 = number
            elif number >= high02 and number != high01:
                high02 = number
            elif number >= high03 and number != high01 and number != high02:
                high03 = number

    print(high01)
    print(high02)
    print(high03)