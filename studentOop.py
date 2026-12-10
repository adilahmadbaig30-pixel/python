# buggy_student_manager.py


class Student:
    def __init__(self, name, age, grades):
        self.name = name
        self.age = age
        self.grades = {}

    def add_grade(self, subject, score):
        self.grades[subject] = score

    def average(self):
        total = 0
        for score in self.grades.values():
            total += score

            return total / len(self.grades)

    def show_grades(self):
        for subject, score in self.grades.items():
            print(subject, ": ", score)


s1 = Student("Ali", 20, {})
s1.add_grade(
    "Math",
    85,
)
s1.add_grade(
    "English",
    90,
)
s1.show_grades()


print("Average:", s1.average())

# print("check")
