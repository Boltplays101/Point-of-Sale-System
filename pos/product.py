# product.py
class Product:
    """ Inputs for the Product Class
            id = the unique id of the product | string
            name = name of product | string
            price = price of product | float
    """ 
    def __init__(self, id, name, price):
        self.id = id
        self.name = name
        self.price = price
    
    "Compares the id, name, and price of another product with this one"
    def __eq__(self, other):
        return self.id == other.id and self.name == other.name and self.price == other.price