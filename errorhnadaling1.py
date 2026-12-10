
students = []

def add_student():
    try:
        name = input("Enter your name: ")

        roll_number = int(input("Enter your roll number: "))

        student = {
            "name": name,
            "roll_number": roll_number
        }

        students.append(student)

        print("Student added successfully!")

    except ValueError:
        print("Error: Roll number must be an integer.")

    print(students)


add_student()

                       