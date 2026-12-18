import sys
for line in sys.stdin:
    data = list(map(int, line.split()))
    n = data[0]
    nums = data[1:]
    diff = []
    for i in range(len(nums)-1):
        diff.append(abs(nums[i]-nums[i+1]))
    diff.sort()
    if diff == list(range(1, n)):
        print("Jolly")
    else:
        print("Not jolly")
