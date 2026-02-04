words = "red, white, black, red, green, black"
word_list = sorted(set(words.replace(" ", "").split(",")))

print(", ".join(word_list))
