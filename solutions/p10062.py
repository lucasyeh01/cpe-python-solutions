import sys
first = True
for line in sys.stdin:
    line = line.rstrip("\r\n")
    count = {}
    if first != True:
        print()
    first = False
    for ch in line:
        a = ord(ch)
        if a in count:
            count[a] += 1
        else:
            count[a] = 1
    items = list(count.items())
    items.sort(key = lambda x: (x[1], -x[0]))
    for a, b in items:
        print(a, b)
