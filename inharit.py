class parent:
    def __init__(self, name):
        self.name = name


class child(parent):
    def __init__(self, name, age):

        super().__init__(name)
        self.age = age

    def Display(self):
        print(f"my name {self.name}, and my age{self.age} ")


c1 = child("Ali", 20)
c1.Display()
