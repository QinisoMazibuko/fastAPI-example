# classes 

class Product:
    def __init__(self, name:str, price:float, quantity:int):
        self.name = name
        self.price = price
        self.quantity = quantity
    

    def sub_total(self) -> float:
        return self.price * self.quantity

    def __str__(self) -> str:
        return f"Product: {self.name} | Price: {self.price} | Quantity: {self.quantity}"

    def total_with_vat(self, vat_rate:float = 0.15) -> float:
        return self.sub_total() * (1 + vat_rate)


product = Product("Laptop", 1000, 10)


print(product)   # uses __str__
print("subTotal:", product.sub_total())
print("Total with VAT:", product.total_with_vat())