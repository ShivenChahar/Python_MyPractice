class Car:
    total_car = 0       # This is a variable which stores the Car count.
    def __init__(self, brand, model):
        self.__Brand = brand          # This Attribute is set to be private(Encapsulation)
        self.__Model = model            # Attributes of a Class.
        Car.total_car += 1            # This is a Attriubte which gains +1 when a Car is added.
    def full_name(self):
        return f"{self.__Brand}&{self.__Model}"    # This is a Method (Called By)->at postfix ()
    def get_brand(self):              # This is a Getter method for the Private Attribute.
        return self.__Brand
    def fuel_type(self):          # This is a method showing the fuel type for a particular Class(Polymorphism).
        return "Diesel or Petrol"
    @staticmethod                # This is a decorator used to restrict the user on some parameters
    def general_description():   # As we are using @staticmethod we do not need the self linkage.
        return "Cars are soo Expensive these Days!"
    @property         # Descriptioin for this is given below.
    def model(self):
        return self.__Model


# This is for Multiple Inheritance.
class Battery:
    def battery_info(self):
        return "This is Battery"

class Engine:
    def engine_info(self):
        return "This is Engine"

class ElectricCar2(Car, Engine, Battery):
    pass
electricCar2 = ElectricCar2("BYD", "B6")
print(electricCar2.engine_info())
print(electricCar2.battery_info())
print(ElectricCar2.__mro__)
# ElectricCar2 will Inherit the Properties of both ShowCasing the Multiple Inheritance.


class ElectricCar(Car):         # Another Class inheriting from the Parent Class.
    def __init__(self,brand,model,battery):
        super().__init__(brand, model)         # (Super)This is a Keyword which is used to inherit the properties directly.
        self.Battery = battery
    def fuel_type(self):          # This is a method showing the fuel type for a particular Class(Polymorphism).
        return "Battery"

car1 = Car('Audi', 'R8')    # This is Object or Instance of a Class.
ElectricCar1 = ElectricCar('Tesla', 'A3', "500kwh")     # Instance created for the Child Class.


print(car1.model)
print(car1.get_brand())
print(car1.full_name())
print(car1.fuel_type())
print(Car.general_description())
# print(ElectricCar1.Model)
print(ElectricCar1.full_name())
print(ElectricCar1.fuel_type())
print(Car.total_car)
print(isinstance(ElectricCar1,Car))     # This isinstace() function helps us to check the relation.
print(isinstance(ElectricCar1,ElectricCar))


# This info is for Property Decorator
# @property allows a method to be accessed like an attribute (without parentheses).
# It is used to provide controlled, read-only access to a private variable.
# Here, __Model is private, and this property exposes it safely as `car.model`.
# This helps in encapsulation by hiding internal implementation while allowing access.
# car1.model()   # method call
# car1.model     # looks like variable access

