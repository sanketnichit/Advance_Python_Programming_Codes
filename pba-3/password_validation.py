import re

for i in range(2):
    p = input()

    if re.search("[A-Z]", p) and re.search("[0-9]", p) and re.search(r"[^a-zA-Z0-9\s]", p):
        print(p, "- Valid password")
    else:
        print(p, "- Invalid password")
