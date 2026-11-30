students = {
    "Rahul": 85,
    "Aman": 72,
    "Karan": 91,
    "Rohit": 38,
    "Vikas": 65
}

print(students.keys())
print(students.values())
topper =""

new_passed_name = []
highest_marks = 0
for name,marks in students.items():
    if marks >= 40:
        new_passed_name.append(name)
    if marks > highest_marks:
        highest_marks = marks
        topper = name


print(new_passed_name)
print(highest_marks)
print(topper)