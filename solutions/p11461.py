import math
import sys
for line in sys.stdin:
    a, b = map(int, line.split())
    if a == b == 0:
        break
    left = math.ceil(math.sqrt(a))
    right = math.floor(math.sqrt(b))
    print(right - left + 1)
