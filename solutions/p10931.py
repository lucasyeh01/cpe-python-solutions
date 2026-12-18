import sys
for line in sys.stdin:
    i = int(line)
    count = 0
    binary = ""
    if i == 0:
        break
    while i > 0:
        x = i % 2
        if x == 1:
            count += 1
        binary = str(x) + binary
        i = i // 2
    print(f"The parity of {binary} is {count} (mod 2).")
