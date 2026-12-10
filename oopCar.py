class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def displayDetails(self):
        print(f"brand: {self.brand} , model: {self.model}, year: {self.year}")


class Solution:
    def fun(self, brand, model, year):
        car = Car(brand, model, year)

        car.displayDetails()


s = Solution()
s.fun("toyota", "corrola", "2002")
