import sys
for line in sys.stdin:
    n, m = map(int, line.split())
    if n <= 1 or m <= 1:
        print("Boring!")
        continue
    valid = True
    numbers = []
    numbers.append(n)
    while n != 1:
        if n % m == 0:
            n = n // m
            numbers.append(n)
        else:
            valid = False
            break
    if valid:
        print(*numbers)
    else:
        print("Boring!")
