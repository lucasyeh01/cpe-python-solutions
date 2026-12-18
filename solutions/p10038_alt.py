import sys
for line in sys.stdin:
    data = list(map(int, line.split()))
    n = data[0]
    diff = []
    TF = True
    for i in range(data[0]-1):
        a = abs(data[i+1] - data[i+2])
        if a == 0 or a in diff or a > n-1:
            TF = False
            break
        else:
            diff.append(a)
    if TF == True:
        print("Jolly")
    else:
        print("Not jolly")
