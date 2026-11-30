numbers = [12, 45, 23, 67, 34, 89, 10]
sum = 0 
avg = 0 
for i in numbers:
    sum += i

avg = sum / len(numbers)

print(sum)
print(avg)