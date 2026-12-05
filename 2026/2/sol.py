T = "roygbv"

res = 0

# with open(«inp.txt», «r») as f:
#     inp = f.readline().strip()
#     last_c = ‘r’
#     for c in inp:
#         if c == last_c:
#             res += 6
#         else:
#             a, b = T.index(last_c), T.index(c)
#             if a >= b:
#                 res += b - a + 6
#             else:
#                 res += b - a
#             last_c = c

from collections import Counter

res = 0

with open("inp.txt", "r") as f:
    inp = f.readline().strip()
    # print(inp)
    C = Counter(inp)
    print(C)
    inp = ""
    for c in "rvbgyo":
        inp += c*C[c]

    last_c = 'r'

    for c in inp:
        if c == last_c:
            res += 6
        else:
            a, b = T.index(last_c), T.index(c)
            if a >= b:
                res += b - a + 6
            else:
                res += b - a
            last_c = c

print(res)