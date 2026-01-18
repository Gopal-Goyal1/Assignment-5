

student_data = {"John": 98, "Alice":89, "Carol":78, "Jack":92, "Duke":67}

name = input("Enter the Student's name: ")

if name in student_data:
    print(f"{name}'s marks are: {student_data[name]}")
else:
    print("Student not found")