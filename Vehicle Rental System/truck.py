from vehicle import Vehicle
#subclass of superclass vehicle
class Truck(Vehicle):
    def __init__(self, id, brand, color, price_per_day, status="Available"):
        super().__init__(id, brand, "Truck", color, price_per_day, status)

    def calcost(self, days):
        self.tot_cost = float(self.price_per_day) * days
        return self.tot_cost
