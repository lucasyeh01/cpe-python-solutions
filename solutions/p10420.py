n = int(input())
count = {}
for i in range(n):
    line = input()
    data = line.split()
    country = data[0]
    if country in count:
        count[country] += 1
    else:
        count[country] = 1
for country in sorted(count):
    print(country, count[country])
