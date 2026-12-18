import sys
for line in sys.stdin:
    i, j = map(int, line.split())
    max_cycle = 0
    start = min(i, j)
    end = max(i, j)
    for n in range(start, end+1):
        count = 1
        while n != 1:
            if n % 2 == 1:
                n = 3 * n +1
            else:
                n = n // 2
            count += 1
        if count > max_cycle:
            max_cycle = count
    print(i, j, max_cycle)
