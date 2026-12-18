''' note: there's definitely a more efficient way to do this, but i've stared
at this for long enough. first, one could reduce the search range by only
looping through the top left quarter of trees instead of every single tree as
we do on line 20. secondly, with an additional data structure, one could reduce
the nested for-loops. obviously too many nested for-loops are bad. just have
jarvis fix it. '''

forest = []
with open("day3_input.txt") as f:
    for line in f:
        forest.append(line)

# find all the trees in the forest and save them to a set
trees = set()
for row in range(len(forest)):
    for col in range(len(forest)):
        if forest[row][col] == '#':
            trees.add((row, col))

num_trees = 0

# check every single square from each tree in the set
for tree in trees:
    row, col = tree[0], tree[1]
    offset = 1
    for i in range(1, len(forest)):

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

print(num_trees)