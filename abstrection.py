from abc import ABC, abstractmethod


class Horse(ABC):
    @abstractmethod
    def run(self):
        pass

    @abstractmethod
    def jump(self):
        pass


class PoloHorse(Horse):
    def run(self):
        print("Polo horse is running")

    def jump(self):
        print("Polo horse is jumping")


horse1 = PoloHorse()

horse1.run()
horse1.jump()
