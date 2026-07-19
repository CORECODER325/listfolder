
# Square of each list element between two ranges

start = int(input("Enter start: "))
end = int(input("Enter end: "))

lst = []

for i in range(start, end + 1):
    lst.append(i * i)

print(lst)