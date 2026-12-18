import sys
open_quote = True
ans = ""
for line in sys.stdin:
    for ch in line:
        if ch == '"':
            if open_quote == True:
                ans += "``"
                open_quote = False
            else:
                ans += "''"
                open_quote = True
        else:
            ans += ch
sys.stdout.write(ans.rstrip("\n") + "\n")
