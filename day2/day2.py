REPEATING_STOPS = 'roygbv'

with open('./input.txt', 'r') as input_file:
    input = input_file.read()
    
    distance = 0
    current_index = 0
    for target_waypoint in input:
        current_waypoint = REPEATING_STOPS[current_index]
        while current_waypoint != target_waypoint:
            distance += 1

            current_index = (current_index + 1) % (len(REPEATING_STOPS) - 1)
            current_waypoint = REPEATING_STOPS[current_index]
            
    print(f"Part One: {distance}")