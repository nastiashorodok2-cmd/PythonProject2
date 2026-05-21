class Vehicle:
    def __init__(self, make, model, year, weight):
        self.make = make
        self.model = model
        self.year = year
        self.weight = weight

    def start_engine(self):
        return "The engine is starting..."


class Car(Vehicle):
    def __init__(self, make, model, year, weight, num_doors, num_passengers):
        super().__init__(make, model, year, weight)
        self.num_doors = num_doors
        self.num_passengers = num_passengers

    def drive(self):
        return f"The {self.make} {self.model} is now driving on the road."

    def start_engine(self):
        return "The car's engine is starting..."



class Truck(Vehicle):
    def __init__(self, make, model, year, weight, cargo_capacity, towing_capacity):
        super().__init__(make, model, year, weight)
        self.cargo_capacity = cargo_capacity
        self.towing_capacity = towing_capacity

    def haul(self):
        return f"The {self.make} {self.model} is hauling heavy cargo."

    def start_engine(self):
        return "The truck's engine is starting..."


class Motorcycle(Vehicle):
    def __init__(self, make, model, year, weight, num_wheels, has_sidecar):
        super().__init__(make, model, year, weight)
        self.num_wheels = num_wheels
        self.has_sidecar = has_sidecar

    def ride(self):
        return f"The {self.make} {self.model} is riding on two wheels!"

    def start_engine(self):
        return "The motorcycle's engine is starting..."



car = Car("Toyota", "Camry", 2022, 1500, 4, 5)
truck = Truck("Ford", "F-150", 2021, 2300, 1500, 5000)
motorcycle = Motorcycle("Harley-Davidson", "Iron 883", 2023, 250, 2, False)


print("Виклик специфічних методів")
print(car.drive())
print(truck.haul())
print(motorcycle.ride())
print()


vehicles_list = [car, truck, motorcycle]

print("Демонстрація поліморфізму")

for vehicle in vehicles_list:
    print(f"{vehicle.make} {vehicle.model}: {vehicle.start_engine()}")