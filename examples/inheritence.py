class vehicle:
    def __init__(self, brand):
        self.brand = brand

    
    def start(self):
        return f"Vehicle {self.brand} started"


class car(vehicle):
    def __init__(self, brand: str, model: str):
        super().__init__(brand)
        self.model = model

    def start(self):  # overriding base implementation
        base_msg = super().start()
        return f"{base_msg} 🚗 Model {self.model} is ready!"
        

# example 

v = vehicle("Toyota")
print(v.start())

c = car("Toyota", "Corolla")
print(c.start())