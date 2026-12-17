from collections import Counter

# get the path and the input
path = "roygbv"
program = ""
with open('day2_input.txt') as f:
    program = f.readline().strip()

distance = 0    # total traveled distance
idx = 0         # current position in the roygbv path

# go through the input and add up the distance
for char in program:
    while True:
        idx += 1
        distance += 1
        if path[idx % 6] == char:
            break

print(distance)

# PART 2
path_map = Counter(program)
backwards_path = "rvbgyo"
distance = 0

for c in backwards_path:
    if path_map[c] == 0:    # if the character doesn't exist in our input, skip it
        continue
    while path_map[c] > 1:  # keep adding 6 steps each time we step from r -> r, o -> o, ...
        distance += 6
        path_map[c] -= 1
    distance += 5           # add 5 steps to get to the next character once duplicates are exhausted

print(distance)