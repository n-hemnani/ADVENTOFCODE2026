import time 

forest = []
with open("day3_input.txt") as f:
    for line in f:
        forest.append(line)
limit = min(len(forest), len(forest[0]))

# find all the trees in the forest and save them to a set
trees = set()
for row in range(len(forest)):
    for col in range(len(forest)):
        if forest[row][col] == '#':
            trees.add((row, col))

# check every single square from each tree in the set
num_trees = 0

start = time.perf_counter()

for tree in trees:
    row, col = tree[0], tree[1]
    offset = 1
    for i in range(1, limit):

        # check regular squares
        if (row, col + i) in trees and (row + i, col) in trees and (row + i, col + i) in trees:
            num_trees += 1
        
        # check diagonal squares
        for offset in range(1, i):
            if ((row + offset, col + i - offset) in trees and 
                (row + i - offset, col - offset) in trees and 
                (row + i, col + (i - offset * 2)) in trees):
                num_trees += 1
        i += 1

end = time.perf_counter()
print(f"Elapsed time: {end - start:.6f} seconds")

print(num_trees)