import sys
lines = sys.stdin.readlines()
for j in range(0, len(lines), 2):
    a = lines[j].strip()
    b = lines[j+1].strip()
    count_a = [0] * 26
    count_b = [0] * 26
    for ch in a:
        index = ord(ch) - ord("a")
        count_a[index] += 1
    for ch in b:
        index = ord(ch) - ord("a")
        count_b[index] += 1
    for i in range(26):
        if count_a[i] < count_b[i]:
            times = count_a[i]
        else:
            times = count_b[i]
        letter = chr(i + ord("a"))
        print(letter * times, end = "")
    print()
