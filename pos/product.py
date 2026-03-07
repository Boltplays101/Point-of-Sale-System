# product.py
class Product:

    def __init__(self, id, name, price):
        self.id = id
        self.name = name
        self.price = price
    
    def __eq__(self, other):
        return self.id == other.id and self.name == other.name and self.price and other.price