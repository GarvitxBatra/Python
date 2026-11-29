numbers = [1, 2, 3, 2, 4, 1, 2, 5, 3, 1]

count1 = 0
count2 = 0
count3 = 0
count4 = 0
count5 = 0

for i in numbers:
    if i == 1:
        count1 += 1
    elif i == 2 :
        count2 += 1
    elif i == 3:
        count3 += 1
    elif i == 4:
        count4 += 1
    elif i == 5:
        count5 += 1


frequency = {
    1:count1,
    2:count2,
    3:count3,
    4:count4,
    5:count5
}


print(frequency)