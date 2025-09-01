# activity1_class_design.py

"""
Activity 1: Class Design
This program demonstrates Object-Oriented Programming concepts in Python:
- Class creation
- Constructors (__init__)
- Inheritance
- Encapsulation
"""

class Device:
    """Base class representing a generic device."""

    def __init__(self, brand, model):
        self._brand = brand       # Encapsulation (protected attribute)
        self._model = model

    def device_info(self):
        """Return basic device information."""
        return f"{self._brand} {self._model}"


class Smartphone(Device):
    """Subclass representing a smartphone, inheriting from Device."""

    def __init__(self, brand, model, os, storage):
        super().__init__(brand, model)   # Inheritance
        self.os = os
        self.storage = storage
        self.battery = 100   # Battery percentage

    def make_call(self, number):
        """Simulate making a phone call."""
        return f"Calling {number} from {self.device_info()}..."

    def charge(self, amount):
        """Charge the battery by a given percentage."""
        self.battery = min(100, self.battery + amount)
        return f"Battery charged to {self.battery}%"

    def use_storage(self, amount):
        """Use a certain amount of storage if available."""
        if amount <= self.storage:
            self.storage -= amount
            return f"{amount}GB used, {self.storage}GB remaining."
        return "Not enough storage!"


# Example run
if __name__ == "__main__":
    phone = Smartphone("Samsung", "Galaxy S23", "Android", 256)
    print(phone.device_info())
    print(phone.make_call("+254700123456"))
    print(phone.use_storage(20))
    print(phone.charge(15))
