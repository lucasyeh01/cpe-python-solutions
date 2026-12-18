n = int(input())
for i in range(n):
    s, d = map(int, input().split())
    big = (s + d) // 2
    small = (s - d) // 2
    if s < d:
        print("impossible")
    elif (s + d) % 2 == 1:
        print("impossible")
    else:
        print(big, small)
