N = int(input())
fib = [1, 2]
while fib[-1] < 100000000:
    fib.append(fib[-1] + fib[-2])
fib.pop()
for j in range(N):
    x = int(input())
    answer = ""
    started = False
    n = x
    for i in range(len(fib)-1, -1, -1):
        if n >= fib[i]:
            answer += "1"
            n = n - fib[i]
            started = True
        else:
            if started == True:
                answer += "0"
    print(f"{x} = {answer} (fib)")
