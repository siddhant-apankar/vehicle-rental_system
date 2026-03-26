class Vehicle:
    def __init__(self, name, price, vtype):
        self.name = name
        self.price = price
        self.vtype = vtype
        self.available = True


class Booking:
    def __init__(self, vehicle_name, days):
        self.vehicle_name = vehicle_name
        self.days = days