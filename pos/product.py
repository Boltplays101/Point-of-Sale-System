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
        return (
            isinstance(other, Product)
            and self.id == other.id 
            and self.name == other.name 
            and self.price == other.price)
    
    def __repr__(self):
        return f"Product(id={self.id!r}, name={self.name!r}, price={self.price!r})"

    def __str__(self):
        return f"{self.name} (ID: {self.id}) — ${self.price:.2f}"
