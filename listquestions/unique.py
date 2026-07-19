# Find unique characters of a string

s = input("Enter a string: ")

lst = []

for ch in s:
    if ch not in lst:
        lst.append(ch)

print(lst)