import sys
for line in sys.stdin:
    n = int(line)
    num = []
    for i in range(n):
        a = int(input())
        num.append(a)
    num.sort()
    if n % 2 == 1:
        median = num[n//2]
        left = median
        right = median
    else:
        right = num[n//2]
        left = num[(n//2) - 1]
    count = 0
    for x in num:
        if left <= x <= right:
            count += 1
    possible = right - left + 1
    print(left, count, possible)
