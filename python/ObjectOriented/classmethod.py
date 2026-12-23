class Car:
    def __init__(self, brand):
        self.brand = brand  # INSTANCE ATTRIBUTE
    
    # REGULAR INSTANCE METHOD - PYTHON AUTOMATICALLY PASSES THE OBJECT AS AN ARGUMENT NOT PARAMETER 'SELF'
    def drive(self):
        print(f"{self.brand} is driving!")  # CAN ACCESS INSTANCE ATTRIBUTES THROUGH SELF
    
    # STATIC METHOD - PYTHON DOES NOT PASS THE OBJECT AUTOMATICALLY
    @staticmethod
    def honk():
        print("Beep Beep!")  # CANNOT ACCESS INSTANCE ATTRIBUTES
    
    # CLASS METHOD - PYTHON AUTOMATICALLY PASSES THE CLASS AS 'CLS'
    @classmethod
    def create_ford(cls):
        return cls("Ford")  # CAN CREATE NEW INSTANCES USING THE CLASS

# CREATE INSTANCES
car1 = Car("Toyota")
car2 = Car("Honda")

# WHEN WE CALL AN INSTANCE METHOD, PYTHON AUTOMATICALLY PASSES THE OBJECT
print("\n=== INSTANCE METHOD EXAMPLE ===")
car1.drive()  # PYTHON DOES: Car.drive(car1)
car2.drive()  # PYTHON DOES: Car.drive(car2)

# STATIC METHODS DON'T RECEIVE THE OBJECT AUTOMATICALLY
print("\n=== STATIC METHOD EXAMPLE ===")
car1.honk()  # NO OBJECT IS PASSED
Car.honk()   # CAN BE CALLED ON CLASS DIRECTLY

# CLASS METHODS RECEIVE THE CLASS AUTOMATICALLY
print("\n=== CLASS METHOD EXAMPLE ===")
ford = Car.create_ford()  # PYTHON PASSES Car CLASS AS 'CLS'
ford.drive()  # SHOWS IT CREATED A FORD CAR

# THIS SHOWS WHAT PYTHON IS DOING INTERNALLY
print("\n=== WHAT PYTHON DOES INTERNALLY ===")
print("When you call car1.drive(), Python actually does:")
print("Car.drive(car1)  # PASSES THE OBJECT AUTOMATICALLY")
print("\nWhen you call Car.create_ford(), Python actually does:")
print("Car.create_ford(Car)  # PASSES THE CLASS AUTOMATICALLY")