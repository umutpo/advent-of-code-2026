from collections import Counter
from itertools import permutations

REPEATING_STOPS = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}

def calculateDistance(waypoints):
    distance = 0
    current_location = 'r'
    for target_waypoint in waypoints:
        current_waypoint_index = REPEATING_STOPS[current_location]
        target_waypoint_index = REPEATING_STOPS[target_waypoint]
        if target_waypoint_index > current_waypoint_index:
            distance += (target_waypoint_index - current_waypoint_index)
        elif target_waypoint_index < current_waypoint_index:
            distance += (len(REPEATING_STOPS) - current_waypoint_index + target_waypoint_index)
        else:
            distance += len(REPEATING_STOPS)
            
        current_location = target_waypoint
    
    return distance

def calculateLongest(waypoints):
    freqs = Counter(waypoints)
    perms = [''.join(p) for p in permutations(freqs.keys())]
    
    longest_distance_perm = ''
    longest_distance = 0
    for perm in perms:
        calculated_distance = calculateDistance(perm)
        if calculated_distance > longest_distance:
            longest_distance_perm = perm
            longest_distance = calculated_distance

    expanded_perm = ""
    for char in longest_distance_perm:
        for _ in range(freqs[char]):
            expanded_perm = expanded_perm + char
    
    return calculateDistance(expanded_perm)

with open('./input.txt', 'r') as input_file:
    waypoints = input_file.read()
    
    distance = calculateDistance(waypoints)        
    print(f"Part One: {distance}")
    
    longest_distance = calculateLongest(waypoints)
    print(f"Part Two: {longest_distance}")