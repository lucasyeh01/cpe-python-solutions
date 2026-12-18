import sys
def bangla(a):
    if a >= 10000000:
        bangla(a // 10000000)
        print(" kuti", end = "")
        a = a % 10000000
    if a >= 100000:
        print(" ", a // 100000, " lakh", sep="", end="")
        a = a % 100000
    if a >= 1000:
        print(" ", a // 1000, " hajar", sep="", end="")
        a = a % 1000
    if a >= 100:
        print(" ", a//100, " shata", sep="", end="")
        a = a % 100
    if a > 0:
        print(" ", a, sep="", end="")
case = 1
for line in sys.stdin:
    a = int(line)
    print(f"{case:4d}.", end = "")
    if a == 0:
        print(" 0", end = "")
    else:
        bangla(a)
    print()
    case += 1
