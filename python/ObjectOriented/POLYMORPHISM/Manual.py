class Car:
    def run(self):
        return "Car is running!"
    
class Internet:
    def speed(self):
        return "Internet is running fast!"

objects = [Car(), Internet()]

for obj in objects:
    if isinstance(obj, Car):  # Checking type manually 😓
        print(obj.run())
    elif isinstance(obj, Internet):
        print(obj.speed())

