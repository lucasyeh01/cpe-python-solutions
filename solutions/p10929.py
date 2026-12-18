import sys
for line in sys.stdin:
    n = line.strip()
    if n == "0":
        break
    odd = 0
    even = 0
    for i in range(len(n)):
        if i % 2 == 1:
            odd += int(n[i])
        else:
            even += int(n[i])
    if abs(odd - even) % 11 == 0:
        print(n, "is a multiple of 11.")
    else:
        print(n, "is not a multiple of 11.")
