from collections import Counter

common01 = 0
common02 = 0
common03 = 0

all_numbers = []

FILE = 'puzzle_input.txt'

with open(FILE, 'rt') as file:
    while line := file.readline().strip():
        try:
            number = int(line)
        except ValueError:
            print("Error")
        else:
            # add all numbers to list
            all_numbers.append(number)

    # count all numbers and sort decending
    # returns a list with tuples
    count = Counter(all_numbers).most_common()
    
    result = (count[0][0]) * (count[1][0]) * (count[2][0])

    print(result)
    
    