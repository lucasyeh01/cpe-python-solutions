import sys
case = 1
for line in sys.stdin:
    line = line.strip()
    if line == "":
        continue
    else:
        n = int(line)
        data = list(map(int, input().split()))
    add = []
    TF = data[0] > 0 and all(a < b for a, b in zip(data, data[1:]))
    for i in range(len(data)):
        for j in range(i, len(data)):
            b = data[i]+data[j]
            if b in add:
                TF = False
                break
            else:
                add.append(b)
    if TF == True:
        print(f"Case #{case}: It is a B2-Sequence.")
        print()
    else:
        print(f"Case #{case}: It is not a B2-Sequence.")
        print()
    case += 1
