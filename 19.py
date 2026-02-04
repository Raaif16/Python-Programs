s = "Python is a powerful programming language"
words = s.split()

smallest = min(words, key=len)
largest = max(words, key=len)

print("Smallest:", smallest)
print("Largest:", largest)
