class MyClass:
    x = 5


p1 = MyClass()
print(p1.x)


class student:
    x = 53
    school = "english language"

    def __init__(self, name):
        self.name = name


p1 = student("adil")
print(p1.school)

print(p1.name)
del p1.name


student = {"name": "Ali", "age": 20, "phone": "0300..."}
student.pop("phone", None)  # remove one piece of data

numbers = [10, 20, 30, 40]
del numbers[1]  # removes 20
print(numbers)  # [10, 30, 40]


class MyClass:
    x = 4


p1 = MyClass()
p2 = MyClass()
p3 = MyClass()

print(p1.x)
print(p2.x)
print(p3.x)
