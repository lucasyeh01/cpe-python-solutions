def c_mod(x, M):
    if x >= 0:
        return x % M
    else:
        return -((-x) % M)
while True:
    N, M = map(int, input().split())
    if N == M == 0:
        print("0 0")
        break
    numbers = []
    for i in range(N):
        x = int(input())
        numbers.append(x)
    numbers.sort(key = lambda x: (c_mod(x, M), -(x % 2), x if x % 2 == 0 else -x))
    print(N, M)
    for x in numbers:
        print(x)
