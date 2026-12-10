class Player:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def run(self):
        print(self.name, "is running")

    def stop(self):
        print(self.name, "has stopped")


player1 = Player("adil", 20)
player2 = Player("ahmad", 36)

print(player1.name)
print(player1.age)

print(player2.name)
print(player2.age)
player1.run()
player2.stop()
