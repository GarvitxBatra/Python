numbers = [34, 12, 89, 5, 67, 23, 90]
max = numbers[0]
min = numbers[0]

for i in numbers:
    if i > max:
        max = i
    if i < min:
        min = i
print(max)
print(min)
