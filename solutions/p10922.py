import sys
for line in sys.stdin:
    n = line.strip()
    if n == "0":
        break
    total = 0
    for ch in n:
        total += int(ch)
    degree = 1
    while total > 9:
        new_total = 0
        for i in str(total):
            new_total += int(i)
        total = new_total
        degree += 1
    if total == 9:
        print(f"{n} is a multiple of 9 and has 9-degree {degree}.")
    else:
        print(f"{n} is not a multiple of 9.")
