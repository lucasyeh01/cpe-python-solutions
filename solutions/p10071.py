import sys
for line in sys.stdin:
    v, t = map(int, line.split())
    print(v * t * 2)
