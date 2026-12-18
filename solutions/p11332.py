import sys
for line in sys.stdin:
    n = int(line)
    if n == 0:
        break
    while n >= 10:
        total = 0
        while n > 0 :
            x = n % 10
            total += x
            n = n // 10
        n = total
    print(n)
