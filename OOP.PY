# CLASS CREATED

class Smartphone:
    def __init__(self, brand, model, network):
        self.brand = brand
        self.model = model
        self.network = network
        self.battery = 100

    def make_call(self, number):
        print(f"Calling {number} via {self.network} network...")

    def use_data(self, amount):
        print(f"Using {amount}MB of data on {self.network}.")
        self.battery -= 1

# Create instances
phone1 = Smartphone("Samsung", "S24", "4G")
phone1.make_call("+25190000000")
phone1.use_data(500)


# Polymorphism Challenge! 
class Car:
    def move(self):
        print("Driving 🚗")

class Plane:
    def move(self):
        print("Flying ✈")

class Ship:
    def move(self):
        print("Sailing 🚢")

# Loop through different objects
vehicles = [Car(), Plane(), Ship()]

for v in vehicles:
    v.move()



