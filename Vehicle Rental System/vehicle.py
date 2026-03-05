from abc import ABC, abstractmethod
class Vehicle(ABC):
    def __init__(self,id,brand,vtype,color,price_per_day,status):
        self.id = id
        self.brand = brand
        self.vtype = vtype
        self.color = color
        self.price_per_day = price_per_day
        self.status = status
        self.tot_cost = 0.0
    #abstract class for calculating cost
    @abstractmethod
    def calcost(self,days):
        pass
    
    def __str__(self):
        return f'ID:{self.id},BRAND:{self.brand},TYPE:{self.vtype},COLOR:{self.color},PRICE_PER_DAY:{self.price_per_day},STATUS:{self.status}'
