class Car: 
    def __init__(self,name , brand, color ):
        self.name = name
        self.brand = brand
        self.color = color
    def drive(self):
        print(f"ban dang lai xe {self.name} thuoc hang {self.brand} co mau {self.color}")
kiamoring = Car("Kia Morning", "Kia", "Red")
kiamoring.drive()
bugatti = Car("Bugatti Veyron", "Bugatti", "Blue")
bugatti.drive()