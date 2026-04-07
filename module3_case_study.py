"""
Program Name: Module 3 Lab - Case Study: Lists, Functions, and Classes
Author: Damola Oluniran
Date last updated: April 6, 2026
Purpose: This program demonstrates the use of classes, inheritance, and user input
         to store and display automobile information.
"""

# Superclass
class Vehicle:
    def __init__(self, vehicle_type):
        self.vehicle_type = vehicle_type


# Subclass inheriting from Vehicle
class Automobile(Vehicle):
    def __init__(self, year, make, model, doors, roof):
        super().__init__("car")  # vehicle type is always car
        self.year = year
        self.make = make
        self.model = model
        self.doors = doors
        self.roof = roof

    # Method to display information
    def display_info(self):
        print("\nVehicle Information:")
        print(f"Vehicle type: {self.vehicle_type}")
        print(f"Year: {self.year}")
        print(f"Make: {self.make}")
        print(f"Model: {self.model}")
        print(f"Number of doors: {self.doors}")
        print(f"Type of roof: {self.roof}")


# Main program
def main():
    print("Enter vehicle details:")

    year = input("Enter the year: ")
    make = input("Enter the make: ")
    model = input("Enter the model: ")

    # Validate doors input
    while True:
        doors = input("Enter number of doors (2 or 4): ")
        if doors in ["2", "4"]:
            break
        else:
            print("Invalid input. Please enter 2 or 4.")

    # Validate roof input
    while True:
        roof = input("Enter type of roof (solid or sun roof): ").lower()
        if roof in ["solid", "sun roof"]:
            break
        else:
            print("Invalid input. Please enter 'solid' or 'sun roof'.")

    # Create object
    car = Automobile(year, make, model, doors, roof)

    # Display result
    car.display_info()


# Run the program
if __name__ == "__main__":
    main()