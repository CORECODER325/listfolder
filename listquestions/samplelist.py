
# Reverse each string and the list order

lst = ['Red', 'Green', 'White', 'Black', 'Pink', 'Yellow']

result = []

for i in lst[::-1]:
    result.append(i[::-1])

print(result)