# with open("inp.txt", "r") as f:
#     Commands = list(map(lambda x: x[1:len(x)-1], f.readline().strip().split(" ")))
#     # print(Commands)

#     def foo(x, com) -> int:
#         match com[0]:
#             case '*':
#                 return x * int(com[1:])
#             case 'o':
#                 return int(oct(x)[2:])
#             case 'b':
#                 return x // 10
#             case '/':
#                 return x // int(com[1:])
#         if "->" in com:
#             a, b = com.split("->")
#             return int(str(x).replace(a, b))

#         return 10*x + int(com)


#     S = set()

#     for c1 in Commands:
#         for c2 in Commands:
#             for c3 in Commands:
#                 tr = 0
#                 tr = foo(tr, c1)
#                 tr = foo(tr, c2)
#                 tr = foo(tr, c3)
#                 S.add(tr)

#     print(sum(S))


with open("inp.txt", "r") as f:
    Commands = list(map(lambda x: x[1:len(x)-1], f.readline().strip().split(" ")))
    # print(Commands)

    def foo(x, com) -> int:
        match com[0]:
            case '*':
                return x * int(com[1:])
            case 'o':
                return int(oct(x)[2:])
            case 'b':
                return x // 10
            case '/':
                return x // int(com[1:])
        if "->" in com:
            a, b = com.split("->")
            return int(str(x).replace(a, b))

        return 10*x + int(com)

    S = set()
    S.add(0)

    smth_changed = True

    while smth_changed:
        smth_changed = False
        # if some element was added we flip smth_changed
        # to true and continue looking
        # At most len(S) will be 10'000 
        # (all numbers up to 5 digits)
        for command in Commands:
            temp = set()
            for s in S:
                n = foo(s, command)
                if n in S or n in temp or n > 9999:
                    continue
                smth_changed = True
                temp.add(n)
            S = S.union(temp)

    print(sum(S))



