class farword:
    def __init__(self):
        self.name = "public atribute"
        self.age = 20
        self.salary = 300000

    def show(self):
        print("inside the class")
        print("public", self.name)
        print("protect", self.age)
        print("private", self.salary)


obj = farword()
obj.show()
