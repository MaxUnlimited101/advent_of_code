from collections import Counter

arr = []
with open("inp.txt", "r") as f:
    arr = map(int, f.readlines())

C = Counter(arr)

# mc = C.most_common(3)
# res = 1

# for id in mc:
#     res *= id[0]

mc = C.most_common()
res = 1

for i in range(len(mc)-1, len(mc)-4, -1):
    res *= mc[i][0]

print(res)