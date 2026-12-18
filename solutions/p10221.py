import sys
import math
for line in sys.stdin:
    s, a, unit = line.split()
    s = int(s)
    a = int(a)
    r = 6440 + s
    if unit == "min":
        a = a / 60
    if a > 180:
        a = 360 - a
    angle = math.radians(a)
    arc = r * angle
    chord = 2 * r * math.sin(angle / 2)
    print(f"{arc:.6f} {chord:.6f}")
