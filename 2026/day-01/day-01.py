import heapq

data = {}
with open("data.txt", "r") as file:
    for line in file:
        i = line.strip()
        if i:
            data[i] = data.get(i, 0) + 1

# part 1
# top_3 = sorted(data.items(), key=lambda item: item[1], reverse=True)[:3]

# part1_res = 1
# for i, k in top_3:
#     part1_res = part1_res * int(i)

# print(part1_res)

# part 2
# least_3 = sorted(data.items(), key=lambda item: item[1])[:3]
# part2_res = 1
# for i, k in least_3:
#     part2_res = part2_res * int(i)

# print(part2_res)


# max_k1 = max_k2 = max_k3 = None
# max_v1 = max_v2 = max_v3 = 0

# min_k1 = min_k2 = min_k3 = None
# min_v1 = min_v2 = min_v3 = float('inf')

# for k, v in data.items():
#     if v > max_v1:
#         max_v3, max_k3 = max_v2, max_k2
#         max_v2, max_k2 = max_v1, max_k1
#         max_v1, max_k1 = v, k
#     elif v > max_v2:
#         max_v3, max_k3 = max_v2, max_k2
#         max_v2, max_k2 = v, k
#     elif v > max_v3:
#         max_v3, max_k3 = v, k

#     if v < min_v1:
#         min_v3, min_k3 = min_v2, min_k2
#         min_v2, min_k2 = min_v1, min_k1
#         min_v1, min_k1 = v, k
#     elif v < min_v2:
#         min_v3, min_k3 = min_v2, min_k2
#         min_v2, min_k2 = v, k
#     elif v < min_v3:
#         min_v3, min_k3 = v, k

# print(int(max_k1) * int(max_k2) * int(max_k3))
# print(int(min_k1) * int(min_k2) * int(min_k3))

part1_res = 1
top_3 = heapq.nlargest(3, data.items(), key=lambda i: i[1])
for i, k in top_3:
    part1_res = part1_res * int(i)

print(part1_res)

bottom_3 = heapq.nsmallest(3, data.items(), key=lambda i: i[1])
part2_res = 1
for i, k in bottom_3:
    part2_res = part2_res * int(i)

print(part2_res)