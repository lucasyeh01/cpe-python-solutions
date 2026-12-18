T = int(input())
for case in range(1, T+1):
    matrix = []
    valid = True
    line = input()
    data = line.split()
    n = int(data[2])
    for a in range(n):
        row = list(map(int, input().split()))
        matrix.append(row)
    for i in range(n):
        for j in range(n):
            if matrix[i][j] < 0:
                valid = False
            if matrix[i][j] != matrix[n - 1 - i][n - 1 - j]:
                valid = False
    if valid == True:
        print(f"Test #{case}: Symmetric.")
    else:
        print(f"Test #{case}: Non-symmetric.")
