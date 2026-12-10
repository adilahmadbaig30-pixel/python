class person:
    def __init__(self, name):
        self.name = name

    def printName(self):
        print(self.name)


p1 = person("asif")
p2 = person("sami")

p1.printName()
p2.printName()
