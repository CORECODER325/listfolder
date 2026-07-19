
# Find the smallest number in a list

n = int(input("Enter number of elements: "))

lst = []

for i in range(n):
    lst.append(int(input()))

print("Smallest number =", min(lst))