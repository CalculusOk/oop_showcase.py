# Base Class
class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.battery = battery

    def call(self, contact):
        print(f"{self.model} is calling {contact}... ")

    def charge(self, amount):
        self.battery += amount
        if self.battery > 100:
            self.battery = 100
        print(f"{self.model} charged. Battery: {self.battery}% ")

    def info(self):
        print(f"{self.brand} {self.model} | Storage: {self.storage}GB | Battery: {self.battery}%")

# Subclass
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, battery, cooling_system):
        super().__init__(brand, model, storage, battery)
        self.cooling_system = cooling_system

    def play_game(self, game):
        if self.battery > 20:
            print(f"Playing {game}  on {self.model} with {self.cooling_system} cooling system!")
            self.battery -= 20
        else:
            print("Battery too low to play games! ")

# Example Usage
phone1 = Smartphone("Samsung", "Galaxy S24", 256, 85)
phone1.info()
phone1.call("Alice")
phone1.charge(10)

gaming_phone = GamingPhone("Asus", "ROG Phone 7", 512, 50, "Liquid Cooling")
gaming_phone.info()
gaming_phone.play_game("PUBG Mobile")
gaming_phone.charge(30)


class Vehicle:
    def move(self):
        pass

class Car(Vehicle):
    def move(self):
        print("Driving ")

class Plane(Vehicle):
    def move(self):
        print("Flying ")

class Boat(Vehicle):
    def move(self):
        print("Sailing ")

class Bike(Vehicle):
    def move(self):
        print("Cycling ")

# Example usage
vehicles = [Car(), Plane(), Boat(), Bike()]

for v in vehicles:
    v.move()

