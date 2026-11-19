students = {}

while True:
    print("\n=== Student Management System ===")
    print("1. Add student")
    print("2. View students")
    print("3. Search student")
    print("4. Exit")

    choice = input("Enter your choice: ")

    # Multiple-branch selection
    match choice:
        case "1":
            name = input("Enter student name: ")
            student_id = input("Enter student ID: ")

            # Nested if statements
            if student_id not in students:
                if name.strip():
                    students[student_id] = name
                    print("Student added successfully!")
                else:
                    print("Name cannot be empty.")
            else:
                print("Student ID already exists.")

        case "2":
            if students:
                print("\nStudent List:")
                for student_id, name in students.items():
                    print(student_id, "-", name)
            else:
                print("No students found.")

        case "3":
            student_id = input("Enter student ID: ")

            # Conditional expression
            result = (
                students[student_id]
                if student_id in students
                else "Student not found"
            )
            print(result)

        case "4":
            print("Goodbye!")
            break

        case _:
            print("Invalid choice. Try again.")