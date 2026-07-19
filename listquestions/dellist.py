# Remove duplicate elements from a list

lst = [1, 1, 2, 3, 4, 4, 5, 1]

result = []

for i in lst:
    if i not in result:
        result.append(i)

print(result)