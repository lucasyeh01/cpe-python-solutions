import sys
for line in sys.stdin:
    line = line.strip()
    total = 0
    max_value = 0
    found = False
    for ch in line:
        if ch == "+" or ch == "-":
            continue
        elif "0" <= ch <= "9":
            value = int(ch)
        elif "A" <= ch <= "Z":
            value = ord(ch) - ord("A") +10
        elif "a" <= ch <= "z":
            value = ord(ch) - ord("a") +36
        total += value
        if max_value < value:
            max_value = value
    start = max(max_value + 1, 2)
    for N in range(start, 63):
        if total % (N - 1) == 0:
            print(N)
            found = True
            break
    if found == False:
        print("such number is impossible!")
