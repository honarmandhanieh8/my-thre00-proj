class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def info_display(self):
        print(f"برند: {self.brand}")
        print(f"مدل: {self.model}")

class Car(Vehicle):
    def __init__(self, brand, model, doors):
        super().__init__(brand, model)
        self.doors = doors
    
    def info_display(self):
        super().info_display()  
        print(f"تعداد درب: {self.doors}")

class Motorcycle(Vehicle):
    def __init__(self, brand, model, has_sidecar):
        super().__init__(brand, model)
        self.has_sidecar = has_sidecar
    
    def info_display(self):
        super().info_display() 
        if self.has_sidecar:
            print("دارای سایدکار: بله")
        else:
            print("دارای سایدکار: خیر")

print("وسیله نقلیه:")
v1 = Vehicle("تولید عمومی", "X200")
v1.info_display()

print("\nmاشین:")
car1 = Car("پژو", "206", 4)
car1.info_display()

print("\nموتورسیکلت:")
motor1 = Motorcycle("هوندا", "CBR", False)
motor1.info_display()