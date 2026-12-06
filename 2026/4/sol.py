# [??vg??g?] - should be 3 (gvv)
# [?y??y??] - should be 1 (y)
# [vy?g???v] - should be 5 (vyvgv)
# [??vg?v] - should be 3 (gvv)

# [??y???g] - should be 3 (gyy)
# [o?????b] - should be 4 (obbb)

# [b??o??bb] - should be 5 ()
# [o??v???y] - should be 5 (ovyvo)
# [rgbrgbrgbr] - should be 3 (rgb)
# [br??yr??] - 6
# [????vb?v] - 3
# [??bryv??] - 4
# [?v?byo??] - 5?
# [b?v?y??] - 3
# [g?rv?g?r] - 5

with open("inp.txt", "r") as f:
    L = list(map(lambda x: x.strip(), f.readlines()))
    # L = ["??vg??g?", "?y??y??", "vy?g???v", "??vg?v"]
    L = ["g?rv?g?r"]
    # print(L)

    res = 0
    for line_c in L:
        line = line_c
        SL = set(line)
        min_len = len(SL) - (1 if '?' in SL else 0)
        if min_len == 0:
            min_len = 1
        n = len(line)
        for cur_len in range(min_len, n):
            found = False
            f = False
            for i in range(cur_len):
                M = {}
                for j in range(cur_len, n, cur_len):
                    if i+j >= n:
                        break
                    # print(f"{(i,j,M, cur_len)}")
                    if line[i] == '?':
                        if i in M:
                            if M[i] != line[i+j] and line[i+j] != '?':
                                f = True
                                break
                            else:
                                continue
                        elif line[i+j] != '?':
                            M[i] = line[i+j]
                            continue

                    if line[i] != line[i+j] and line[i+j] != '?':
                        f = True
                        break
                
            if not f:
                res += cur_len
                found = True
                print(f"[{line}]: {cur_len}")
                break

            if found:
                break

    print(res)
                




