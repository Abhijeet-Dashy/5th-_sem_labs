class Car:
    def __init__(self, name, company):
        self.name = name
        self.company = company
    def display_info(self):
        print(f"Car Name: {self.name}, Company: {self.company}")
    
my_car = Car("Model S", "Tesla")
my_car.display_info()



    