with open("inp.txt", "r") as f:
    L = list(map(lambda x: x.strip()[:] , f.readlines()))

    m, n = len(L), len(L[0])
    print(L)

    def check_rect(i,j, tl):
        if L[i][j+tl] == '#' and L[i+tl][j+tl] == '#' and L[i+tl][j] == '#':
            return True
        return False

    S = set()

    res = 0
    for i in range(m):
        for j in range(n):
            if L[i][j] == '.':
                continue

            S.add((i,j))
            
            for tl in range(1,min(m-i, n-j)):
                if check_rect(i,j,tl):
                    res += 1

    # by having 3 point we can pinpoint the 4th point of the square to check if its a valid square
    # by checking manhattan distance

    # A -- B
    # |    |
    # C -- D?

    def dist(a: tuple, b: tuple):
        return abs(a[0]-b[0])+abs(a[1]-b[1])

    def find_vector(a, b):
        return (b[0]-a[0], b[1]-a[1])

    def add_vector_to_point(a, vb):
        return (a[0]+vb[0], a[1]+vb[1])

    res2 = 0

    # for a in S:
    #     S_p = S - {a}
    #     for b in S_p:
    #         S_pp = S_p - {b}
    #         for c in S_pp:
    #             # A -- B
    #             # |    |
    #             # C -- D?
    #             if dist(a, b) == dist(a,c) and 2 * dist(a, c) == dist(b, c):
    #                 # we found a valid part of a square ABC(D)
    #                 # now we can add vector AB to point C to get point D 
    #                 # because AB and CD are parallel and in one direction
    #                 d = add_vector_to_point(c, find_vector(a, b))
    #                 if d in S_pp:
    #                     res2 += 1                

    # # divide by 4 since squares are symmetrical twice
    # print(res + res2/4)

    # clockwise rotation of vector
    # (x,y) in cartesian system
    # ++, +-, --, -+
    # for example (1,0) -> (0,-1)
    def get_vector_90deg_clockwise(a):
        return (a[1], -a[0])

    for a in S:
        S_p = S - {a}
        for b in S_p:
            S_pp = S_p - {b}
            # A -- B
            # |    |
            # C? -- D?
            
            ab = find_vector(a,b)
            bd = get_vector_90deg_clockwise(ab)
            dc = get_vector_90deg_clockwise(bd)

            d = add_vector_to_point(b, bd)
            c = add_vector_to_point(d, dc)

            if c in S_pp and d in S_pp:
                res2 += 1

            # or

            # A -- B?
            # |    |
            # C?-- D

            # but we dont need to count this since if such points A and D exist 
            # then there must exist points B and C for it to be a proper square
            # and if this square ABCD exists, we have found it in case 1 (above case)


    # divide by 4 since AB can be found in same square 4 times (cuz 4 sides in square)
    print(res2/4)


# runs for around 14 seconds on mac pro m3 

# as it turned out current algo is O(n3) cuz `S_p = S - {a}` is copying
# whole set, stupid mistake by me
# so possible in O(n2)

