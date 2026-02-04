s = "aaabbbccdaa"
result = s[0]

for ch in s[1:]:
    if ch != result[-1]:
        result += ch

print(result)

