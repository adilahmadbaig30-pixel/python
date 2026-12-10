roll_number = int(input("Enter your roll number: "))
name = input("Enter your name: ")
marks = int(input("Enter your marks: "))


class Student:
    def __init__(self, roll_number, name, marks):
        self.roll_number = roll_number
        self.name = name
        self.marks = marks

    def display(self):
        print(
            f"Roll Number: {self.roll_number}, Name: {self.name}, Marks: {self.marks}"
        )


s1 = Student(roll_number, name, marks)
s1.display()
print(s1)
print(type(s1))
print(type(roll_number))
