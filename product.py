from abc import ABC, abstractmethod

# Abstract Parent Class
class Product(ABC):
    def __init__(self, name, price):
        self.__name = name      # Encapsulation
        self.__price = price

    def get_details(self):
        return self.__name, self.__price

    @abstractmethod
    def display(self):
        pass


# Child Class - Grocery Product
class GroceryProduct(Product):
    def __init__(self, name, price, expiry):
        super().__init__(name, price)
        self.__expiry = expiry

    def display(self):
        name, price = self.get_details()
        print("\nGrocery Product")
        print("Name:", name)
        print("Price:", price)
        print("Expiry Date:", self.__expiry)


# Child Class - Electronic Product
class ElectronicProduct(Product):
    def __init__(self, name, price, warranty):
        super().__init__(name, price)
        self.__warranty = warranty

    def get_warranty(self):
        return self.__warranty

    def display(self):
        name, price = self.get_details()
        print("\nElectronic Product")
        print("Name:", name)
        print("Price:", price)
        print("Warranty:", self.__warranty, "years")


# Multilevel Inheritance
class ElectronicMobileProduct(ElectronicProduct):
    def __init__(self, name, price, warranty, model):
        super().__init__(name, price, warranty)
        self.__model = model

    def display(self):
        name, price = self.get_details()
        print("\nElectronic Mobile Product")
        print("Name:", name)
        print("Price:", price)
        print("Model:", self.__model)
        print("Warranty:", self.get_warranty(), "years")


# Creating Objects
g1 = GroceryProduct("Rice", 1000, "10-12-2026")
e1 = ElectronicProduct("Laptop", 60000, 2)
m1 = ElectronicMobileProduct("Smartphone", 25000, 1, "Samsung S24")

# Calling methods
g1.display()
e1.display()
m1.display()