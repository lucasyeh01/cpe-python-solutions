import sys
for line in sys.stdin:
    S, D = map(int, line.split())
    left = S
    right = D
    while left < right:
        mid = (left + right) // 2
        total = (S + mid) * (mid - S + 1) // 2
        if total >= D:
            right = mid
        else:
            left = mid + 1
    print(left)
