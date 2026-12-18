
# Parent class
class Vehicle:

    def __init__(self, vehicle_number, rent_per_day):
        self.__vehicle_number = vehicle_number
        self.rent_per_day = rent_per_day

    # Getter method
    def get_vehicle_number(self):
        return self.__vehicle_number

    def display_details(self, days):
        print("Vehicle Number:", self.get_vehicle_number())
        print("Rent per day:", self.rent_per_day)
        print("Total Rent:", self.rent_per_day * days)


# Child class
class Car(Vehicle):

    def __init__(self, vehicle_number, rent_per_day, number_of_seats):
        super().__init__(vehicle_number, rent_per_day)
        self.number_of_seats = number_of_seats

    def display_details(self, days):
        super().display_details(days)
        print("Number of seats:", self.number_of_seats)


# Grandchild class
class ElectricCar(Car):

    def __init__(self, vehicle_number, rent_per_day,
                 number_of_seats, battery_capacity):

        super().__init__(vehicle_number, rent_per_day, number_of_seats)
        self.battery_capacity = battery_capacity

    def display_details(self, days):
        super().display_details(days)
        print("Battery Capacity:", self.battery_capacity, "kWh")


# Creating object
e1 = ElectricCar("TN36AB1234", 2000, 5, 75)

# Displaying details
e1.display_details(3)
