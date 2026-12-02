# Day 1: Dusty Shed

To simplify, given a list of ids of all the parts present in a shed, we need to find the most and leat common 3 items for part 1 and part 2 respectively.

## Bruteforce

First i made a map of all the ids with their counts. And with this, i sorted the map twice, once descending and then ascending, based on the value as key and took the first 3 items.

```py
# part 1
top_3 = sorted(data.items(), key=lambda item: item[1], reverse=True)[:3]

part1_res = 1
for i, k in top_3:
    part1_res = part1_res * int(i)

# part 2
least_3 = sorted(data.items(), key=lambda item: item[1])[:3]
part2_res = 1
for i, k in least_3:
    part2_res = part2_res * int(i)
```

## Optimised

Next, i am going through the map items and taking the 3 largest items using the if-else logic. Complex to read but i got the answer in O(N) time.

```py
max_k1 = max_k2 = max_k3 = None
max_v1 = max_v2 = max_v3 = 0

min_k1 = min_k2 = min_k3 = None
min_v1 = min_v2 = min_v3 = float('inf')

for k, v in data.items():
    if v > max_v1:
        max_v3, max_k3 = max_v2, max_k2
        max_v2, max_k2 = max_v1, max_k1
        max_v1, max_k1 = v, k
    elif v > max_v2:
        max_v3, max_k3 = max_v2, max_k2
        max_v2, max_k2 = v, k
    elif v > max_v3:
        max_v3, max_k3 = v, k

    if v < min_v1:
        min_v3, min_k3 = min_v2, min_k2
        min_v2, min_k2 = min_v1, min_k1
        min_v1, min_k1 = v, k
    elif v < min_v2:
        min_v3, min_k3 = min_v2, min_k2
        min_v2, min_k2 = v, k
    elif v < min_v3:
        min_v3, min_k3 = v, k

```

## Best

There is another approach using min and max heaps of size 3 as we just need the top 3 and least 3.

As the heap size is 3 and we are going through all the counts and replacing just the root, the time complexity will be O(N log 3) which is just O(N). Easy to read and best approach.

```py
import heapq

top_3 = heapq.nlargest(3, data.items(), key=lambda i: i[1])
bottom_3 = heapq.nsmallest(3, data.items(), key=lambda i: i[1])
```