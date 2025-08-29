# oop_assignment.py

# =========================
# Assignment 1: Smartphone Class 🏗️
# =========================

# Base class
class Smartphone:
    def __init__(self, brand, model, price):
        self.brand = brand         # Public attribute
        self.__model = model       # Private attribute (encapsulation)
        self.price = price

    def show_info(self):
        print(f"Brand: {self.brand}, Model: {self.__model}, Price: ${self.price}")

    def update_price(self, new_price):
        if new_price > 0:
            self.price = new_price
        else:
            print("Invalid price!")

# Inherited class
class GamingPhone(Smartphone):
    def __init__(self, brand, model, price, cooling_system):
        super().__init__(brand, model, price)
        self.cooling_system = cooling_system

    # Access private variable via parent method
    def show_gaming_features(self):
        print(f"{self.brand} phone with special {self.cooling_system} cooling system.")

# Objects
print("=== Smartphones ===")
phone1 = Smartphone("Apple", "iPhone 15", 1200)
phone1.show_info()

phone2 = GamingPhone("Asus", "ROG Phone 7", 999, "Advanced Cooling")
phone2.show_info()
phone2.show_gaming_features()


# =========================
# Activity 2: Polymorphism Challenge 🎭
# =========================

class Car:
    def move(self):
        print("Driving 🚗")

class Plane:
    def move(self):
        print("Flying ✈️")

# Function demonstrating polymorphism
def start_movement(vehicle):
    vehicle.move()

print("\n=== Polymorphism Demo ===")
car = Car()
plane = Plane()

start_movement(car)    # Driving 🚗
start_movement(plane)  # Flying ✈️
