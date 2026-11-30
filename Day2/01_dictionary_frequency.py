# Problem Statement:

# You are given a list of integers. Write a Python program to count how many times each number appears in the list and store the frequency in a dictionary.



# method 1 

numbers = [1, 2, 2, 3, 1, 4, 2, 5, 3, 1, 4]

count1 = 0
count2 = 0
count3 = 0
count4 = 0
count5 = 0
for num in numbers:
    if num == 1 :
        count1 += 1
    if num == 2:
        count2 += 1
    if num == 3:
        count3 += 1
    if num == 4:
        count4 += 1
    if num == 5:
        count5 += 1

frequency = {
    1:count1,
    2:count2,
    3:count3,
    4:count4,
    5:count5
}

print(frequency)


# method 2

numbers = [1, 2, 2, 3, 1, 4, 2, 5, 3, 1, 4]

frequency ={}
count = 0
for num in numbers:
    if num not in frequency:
        count =1
    else:
        count+=1
    frequency[num]=count

print(frequency)