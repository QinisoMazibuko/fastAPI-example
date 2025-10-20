from dataclasses import dataclass

@dataclass
class Point:
    x: int
    y: int

# Create an instance __init__
p = Point(10, 20)

# Access attributes 
print(f"Point coordinates: ({p.x}, {p.y})")

# String representation (automatically generated) __str__
print(p)

# Equality comparison (automatically generated) __eq__
q = Point(10, 20)
print(f"Are p and q equal? {p == q}")