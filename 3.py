text = input()

c = 0
for i in text.lower():
    if i.isalpha() and i in "aeiou":
        c += 1

print("Vowels =", c)