import heapq
from collections import defaultdict

# get the list of ids and count frequency of each
ids = []
with open('day1_input.txt') as f:
    for line in f:
        ids.append(line.strip())
count = defaultdict(int)
for val in ids:
    count[val] += 1

# get the 3 most and least frequent elements
maxheap = []    # most frequent
minheap = []    # least frequent
for num, freq in count.items():
    heapq.heappush(maxheap, (freq, num))
    heapq.heappush(minheap, (-freq, num))
    
    if len(maxheap) > 3:
        heapq.heappop(maxheap)
    if len(minheap) > 3:
        heapq.heappop(minheap)

# multiply the results together
result, result2 = 1, 1
for i in range(3):
    result *= int(heapq.heappop(maxheap)[1])
    result2 *= int(heapq.heappop(minheap)[1])

# print answer 1 and answer 2
print(result)
print(result2)