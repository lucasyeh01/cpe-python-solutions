t = int(input())
for a in range(t):
    N, p, I = input().split()
    N = int(N)
    p = float(p)
    I = int(I)
    if p == 0:
        answer = 0
    else:
        answer = ((1-p) ** (I-1) * p / (1 - (1-p) ** N))
    print(f"{answer:.4f}")
