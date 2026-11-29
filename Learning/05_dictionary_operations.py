students = {
    "Rahul": 85,
    "Aman": 72,
    "Karan": 91,
    "Rohit": 38,
    "Vikas": 65
}

print(students.keys())
marks = print(students.values())

new_passed_name = []
for i in students.values():
    if i >= 40:
        new_passed_name.append(i)

print(new_passed_name)

print(max(marks))