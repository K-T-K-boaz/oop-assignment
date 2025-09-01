# activity2_polymorphism.py

"""
Activity 2: Polymorphism Challenge
This program demonstrates polymorphism in Python using different vehicle types.
Each subclass defines its own move() method.
"""

class Vehicle:
    """Base class for vehicles."""

    def move(self):
        raise NotImplementedError("Subclasses must implement this method")


class Car(Vehicle):
    def move(self):
        return "🚗 Driving on the road"


class Plane(Vehicle):
    def move(self):
        return "✈️ Flying in the sky"


class Bicycle(Vehicle):
    def move(self):
        return "🚴 Pedaling along the path"


# Example run
if __name__ == "__main__":
    vehicles = [Car(), Plane(), Bicycle()]
    for v in vehicles:
        print(v.move())
