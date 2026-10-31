class Vehicle:
    def __init__(self, brand):
        self.brand = brand

    def show_info(self):
        print(f"Brand: {self.brand}")

class Car(Vehicle):
    def __init__(self, brand, model):
        super().__init__(brand)
        self.model = model

    def show_info(self):
        super().show_info()
        print(f"Model: {self.model}")

car = Car("Toyota", "Corolla")
car.show_info()