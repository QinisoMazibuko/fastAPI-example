from math import pi


class shape:
    def area(self) -> float:
        raise NotImplementedError("Subclasses must implement this method")

    def perimeter(self) -> float:
        raise NotImplementedError("Subclasses must implement this method")
        

class circle(shape):
    def __init__(self, radius: float):
        self.radius = radius
    
    def area(self) -> float:
        return pi * self.radius ** 2
        
    def perimeter(self) -> float:
        return 2 * pi * self.radius
        
    def __str__(self) -> str:
        return f"Circle(radius={self.radius})"
        
class square(shape):
    def __init__(self, side: float):
        self.side = side
    
    def area(self) -> float:
        return self.side ** 2
    
    def perimeter(self) -> float:
        return 4 * self.side
    
    def __str__(self) -> str:
        return f"Square(side={self.side})"
        
    
# example

shapes = [circle(5), square(4)]
for shape in shapes:
    print(shape)
    print(f"Area: {shape.area()}")
    print(f"Perimeter: {shape.perimeter()}")
    print()
    