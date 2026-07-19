
# Display unique elements (elements that appear only once)

lst = [1, 1, 2, 3, 4, 4, 5, 1]

result = []

for i in lst:
    if lst.count(i) == 1:
        result.append(i)

print(result)