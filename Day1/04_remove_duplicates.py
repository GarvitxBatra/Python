# numbers = [1, 2, 3, 2, 4, 1, 5, 3, 6]

# new = []
# for i in numbers :
#     if i == 1 :
#         new.append(i)
#         break
#     if i == 2:
#         new.append(i)
#         break
#     if i == 3:
#         new.append(i)
#         break
#     if i == 4:
#         new.append(i)
#         break
#     if i == 5:
#         new.append(i)
#         break
#     if i == 6:
#         new.append(i)
#         break

# print(new)



numbers = [1, 2, 3, 2, 4, 1, 5, 3, 6]
new = []
for i in numbers:
    if i not in new:
        new.append(i)

print(new)