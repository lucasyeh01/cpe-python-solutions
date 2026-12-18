T = int(input())
for case in range(T):
    N = int(input())
    P = int(input())
    hartals = []
    for i in range(P):
        h = int(input())
        hartals.append(h)
    a = []
    for j in range(P):
        day = hartals[j]
        while N >= day:
            if day not in a:
                a.append(day)
            day += hartals[j]
    b = []
    for x in range(len(a)):
        if a[x] % 7 == 6 or a[x] % 7 == 0:
            continue
        else:
            b.append(a[x])
    print(len(b))
