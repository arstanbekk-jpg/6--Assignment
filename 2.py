text = input()

c = 0
for i in text.lower():
    if i.isalpha() and i not in "aeiou":
        c += 1

print("Consonants =", c)