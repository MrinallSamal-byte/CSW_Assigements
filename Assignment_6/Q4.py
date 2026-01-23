class Car:
    def __init__(self, make, model):
        self.make = make
        self.model = model
    
    def get_make(self):
        return self.make
    
    def get_model(self):
        return self.model
    
    def set_make(self, make):
        self.make = make
    
    def set_model(self, model):
        self.model = model

car1 = Car("Toyota", "Camry")
car2 = Car(None, None)

print(f"Car 1: {car1.get_make()} {car1.get_model()}")
print(f"Car 2: {car2.get_make()} {car2.get_model()}")

car2.set_make("Honda")
car2.set_model("Civic")
print(f"Car 2 updated: {car2.get_make()} {car2.get_model()}")
