s = "The lyrics is not that poor!"

not_pos = s.find("not")
poor_pos = s.find("poor")

if not_pos != -1 and poor_pos != -1 and poor_pos > not_pos:
    s = s[:not_pos] + "good" + s[poor_pos+4:]

print(s)
