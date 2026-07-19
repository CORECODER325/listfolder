
# Print palindrome strings from a list

lst = ['level', 'hello', '1221', '789', 'wow']

result = []

for i in lst:
    if i == i[::-1]:
        result.append(i)

print(result)