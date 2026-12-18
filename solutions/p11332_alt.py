import sys
for line in sys.stdin:
    T = line.strip()
    if T == "0":
        break
    while len(T) >= 2:
        total = 0
        for ch in T:
            total += int(ch)
        T = str(total)
    print(T)
