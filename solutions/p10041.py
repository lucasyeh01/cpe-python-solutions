t = int(input())
for a in range(t):
    data = list(map(int, input().split()))
    r = data[0]
    houses = data[1:]
    houses.sort()
    median = houses[r//2]
    total = 0
    for i in range(r):
        total += abs(houses[i] - median)
    print(total)
