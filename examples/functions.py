# functions and type hints 

# Define the function
def add(a:float,b:float)->float:
    """Add two numbers"""
    return a + b

# function with default arguments
def greet(name:str="Qiniso") -> str:
    """Greet a person"""
    return f"Hello {name}!"


def calculate_Total(unitPrice:float, quantity:int, vatRate:float = 0.15) -> float:
    """Calculate the total price of an item"""
    subTotal = unitPrice * quantity
    vatAmount = subTotal * vatRate
    return subTotal + vatAmount

# using both 

print(add(6,2))
print(greet())
print(calculate_Total(10,2))
