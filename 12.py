s = "PyThon"

first4 = s[:4]
if sum(ch.isupper() for ch in first4) >= 2:
    print(s.upper())
else:
    print(s)
