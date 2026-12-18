import sys
keyboard = "`1234567890-=qwertyuiop[]\\asdfghjkl;'zxcvbnm,./"
text = sys.stdin.read()
answer = ""
for ch in text:
    c = ch.lower()
    if c in keyboard:
        index = keyboard.index(c)
        answer += keyboard[index - 2]
    else:
        answer += ch
print(answer, end = "")
