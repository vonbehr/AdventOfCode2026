# distance traveled
distance = 0

# sequence of waypoints
waypoints = "roygbv"

# current position of robot on sequence
current_position = 0

FILE = 'puzzle_input.txt'
with open(FILE, 'rt') as file:
    program = file.read()

for color in program:
    print(f"Color: {color}")
    # look up position in waypoints
    point_index = waypoints.index(color)

    if point_index == current_position:
        distance += 6

    elif point_index < current_position:
        distance += (6 - current_position) + point_index

    elif point_index > current_position:
        distance += point_index - current_position

    current_position = point_index

print(distance)
