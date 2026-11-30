s = input().split()
longest = s[0]

for i in s:
    if len(i) > len(longest):
        longest = i

print(longest)