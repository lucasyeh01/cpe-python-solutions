count = [0] * 26
n = int(input())
for i in range(n):
    line = input()
    for ch in line:
        if ch.isalpha():
            ch = ch.upper()
            index = ord(ch) - ord('A')
            count[index] += 1
result = []
for i in range(26):
    if count[i] == 0:
        continue
    letter = chr(i + ord('A'))
    result.append((letter, count[i]))
result.sort(key=lambda x: (-x[1], x[0]))
for letter, num in result:
    print(letter, num)
