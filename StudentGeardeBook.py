students = {
    "Alice": 85,
    "Bob": 90,
    "Charlie": 78
}
print("===== STUDENT GRADE BOOK =====")
for name, marks in students.items():
    print(f"Student: {name}, Marks: {marks}")
name = input("\nEnter student name: ")
marks = int(input("Enter student marks: "))
students[name] = marks
print("\nStudent added successfully!")
print("\n===== UPDATED STUDENT LIST =====")
for name, marks in students.items():
    print(f"{name}: {marks}")
search_name = input("\nEnter student name to search: ")
result = students.get(search_name, "Student not found")
print("Result:", result)
print("\nTotal students:", len(students))
total = 0
for marks in students.values():
    total += marks
average = total / len(students)
print("Class Average:", average)