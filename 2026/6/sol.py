from collections import deque

def bfs(Q: deque, M, sq_len) -> set:
    S = set()
    V = set()
    while len(Q) != 0:
        # print(len(Q))
        u, cost = Q.popleft()
        if u in V:
            continue
        V.add(u)
        if cost == sq_len:
            S.add(u)
            continue
        tt = M[u][1:]
        for v in tt:
            if v in V:
                continue
            Q.append((v, cost+1))
        
    return S

with open("inp.txt", "r") as f:
    L = list(map(lambda x: x.strip(), f.readlines()))

    M: dict[int, list[int]] = {}
    
    for line in L:
        u, lv = line.split('-')
        u = int(u)
        lv = list(map(int, lv.split(',')))


        # first entry always shows vertex degree
        if u not in M: 
            M[u] = [len(lv)]
        else:
            M[u][0] += len(lv)
        
        for v in lv:
            M[u].append(v)
            if v in M:
                # undirectional graph
                if u not in M[v][1:]: # up to 4 elemnts to check, still cursed
                    M[v].append(u)
                # update vertex degree
                M[v][0] += 1
            else:
                # unidirectional graph
                # update vertex degree
                M[v] = [1, u]

    # to find center we launch BFS from 2 random corners
    # corners are vertices with degree=2
    # centre will be the point with same manhattan distance 
    # as length of side of the square

    corners = []

    # theoretically its faster to find first corner
    # and then follow the path of vertices of degree 3 until 
    # we meet another corner (deg=2)
    # this also can be used to find length of the square

    for v in M.keys():
        if M[v][0] == 2:
            corners.append(v)
            break

    # 1 -- 2 -- 3 -- 4 -- 5
    # |    |    |    |    |
    # 6 -- 7 -- 8 -- 9 -- A
    # |    |    |    |    |
    # B -- C -- * -- D -- E
    # |    |    |    |    |
    # E -- F -- G -- H -- I
    # |    |    |    |    |
    # J -- K -- L -- M -- N

    t = corners[0]
    prev_t = -1
    first_pass = True
    sq_len = 0 # distance from 1 corner to another (not diagonal tho)

    # DFS from 1 corner to another only using square side
    # get first corner

    # this also get first midpoint
    while first_pass or M[t][0] != 2:
        first_pass = False
        tl = M[t][1:] # at most copying of 4 ints
        f = False
        for v in tl:
            # print(f"{t}: {v}")
            if M[v][0] == 4:
                continue
            if v == prev_t:
                continue
            if M[v][0] == 2:
                sq_len += 1
                f = True
                corners.append(v)
                break
            
            sq_len += 1

            prev_t = t
            t = v
            break

        if f:
            break
    # get second corner
    first_pass = True
    t = corners[0]
    prev_t = -1

    while first_pass or M[t][0] != 2:
        first_pass = False
        tl = reversed(M[t][1:]) # at most copying of 4 ints
        f = False
        for v in tl:
            # print(f"{t}: {v}")
            if M[v][0] == 4:
                continue
            if v == prev_t:
                continue
            if M[v][0] == 2:
                f = True
                corners.append(v)
                break

            prev_t = t
            t = v
            break

        if f:
            break

    # now we launch DFS from two corners and 
    # look for their intersection (at distance sq_len)

    Q = deque()
    Q.append((corners[0], 0))

    s1 = bfs(Q, M, sq_len)
    
    Q.clear() # should be clear already??
    Q.append((corners[1], 0))
    s2 = bfs(Q, M, sq_len)

    # print("-----------")
    # print(M)
    # print(corners)
    # print(sq_len)
    # print(s1, s2)
    print(s2.intersection(s1)) 


