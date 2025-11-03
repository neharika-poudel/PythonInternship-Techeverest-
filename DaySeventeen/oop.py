class Car:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed

    def start(self):
        print(f"{self.brand} started at {self.speed} km/h.")

car1 = Car("Toyota", 120)
car1.start()
