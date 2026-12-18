import sys
lines = sys.stdin.readlines()
for i in range(0, len(lines), 2):
    answer = 0
    x = int(lines[i])
    coef = list(map(int, lines[i + 1].split()))
    n = len(coef) - 1
    for j in range(n):
        power = n - j
        answer += coef[j] * power * x ** (power-1)
    print(answer)
