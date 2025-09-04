# Parent class
class Vehicle:
    def move(self):
        return "Vehicle is moving..."

# Child class 1
class Car(Vehicle):
    def move(self):
        return "Driving 🚗"

# Child class 2
class Plane(Vehicle):
    def move(self):
        return "Flying ✈️"

# Child class 3
class Boat(Vehicle):
    def move(self):
        return "Sailing 🚤"

# Child class 4
class Bicycle(Vehicle):
    def move(self):
        return "Cycling 🚴"

# Polymorphism in action
vehicles = [Car(), Plane(), Boat(), Bicycle()]

for v in vehicles:
    print(v.move())
