
# Remove 0th, 4th and 5th elements from a list

lst = []

n = int(input("Enter number of elements: "))

for i in range(n):
    lst.append(input())

del lst[5]
del lst[4]
del lst[0]

print(lst)