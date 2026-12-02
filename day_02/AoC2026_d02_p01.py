from collections import Counter

distance = 0
wayoints ="roygbv"

FILE = 'example_input.txt'

with open(FILE, 'rt') as file:
    while line := file.readline().strip():
        for color in line:
            print(color)