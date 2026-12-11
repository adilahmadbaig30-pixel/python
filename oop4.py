def header():
    print("result card")


class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def grade(self):
        if self.marks >= 80:
            return "A"
        elif self.marks >= 60:
            return "B"
        elif self.marks >= 40:
            return "C"
        else:
            return "fail"

    def show(self):
        print(self.name, "marks:", self.marks, "grade:", self.grade())

    header()


d1 = Student("sara", 72)
d1.show()
