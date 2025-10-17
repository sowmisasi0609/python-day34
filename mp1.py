students = {}
n = int(input("Enter the number of students: "))

for i in range(n):
    name = input(f"Enter name of student {i + 1}: ")
    marks = float(input(f"Enter marks of {name}: "))
    students[name] = marks
    average = sum(students.values()) / n
    highest = max(students.values())
    top_students = [name for name, mark in students.items() if mark == highest]
    print("\n--- Results ---")
print(f"Average Marks: {average:.2f}")
print(f"Top Marks: {highest}")

print("Top Performer(s):")
for student in top_students:
    print(f"- {student}")