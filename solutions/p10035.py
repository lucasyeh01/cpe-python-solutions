while True:
    a, b = map(int, input().split())
    if a == 0 and b == 0:
        break
    count = 0
    carry = 0
    while a > 0 or b > 0:
        total = a % 10 + b % 10 + carry
        if total >= 10:
            count += 1
            carry = 1
        else:
            carry = 0
        a = a // 10
        b = b // 10
    if count == 0:
        print("No carry operation.")
    elif count == 1:
        print("1 carry operation.")
    else:
        print(count, "carry operations.")
