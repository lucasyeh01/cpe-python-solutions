T = int(input())
for line in range(T):
    m, d = map(int, input().split())
    days = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30]
    week = ["Friday", "Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday"]
    count = sum(days[:m]) + d
    date = week[count%7]
    print(date)
