# USING LIST..
class Dog:
    def sound(self):
        return "Dog: Woof!"

class Cat:
    def sound(self):
        return "Cat: Meow!"

animals = [Dog(), Cat()] # HERE WE NEED TO CREATE OBJECT BY THIS -> 'DOG()' SO, ONLY WE CAN ACCESS BECAUSE THE METHODS OF CLASS IS HAVE 'self' MEANS FOR 
# EVERY OBJECT U HAVE DIFFERENT DATA NOTE: IF THE PARAMETER IS PRESENT.. 

# IF WE NOT CREATE OBJECT(INSTANCE) AND SELF IS PRESENT IN METHOD THEN METHOD IS NOT ACCESIBLE..


# Using list methods
animals.append(Dog())   # Adding another Dog object
animals.pop(1)          # Removing the Cat object
animals.insert(0, Cat()) # Inserting Cat at index 0

for animal in animals:
    print(animal.sound())  # Calls sound() for each objectf
# -----------------------------------------------------------------------------------------------------------------------------

class Car:
    def run(self):
        return "Car: Running on road!"

class Internet:
    def run(self):
        return "Internet: Running fast!"

objects = {
    "Vehicle": Car(),
    "Network": Internet()
}

# Accessing objects by key
print(objects["Vehicle"].run())  
print(objects["Network"].run())  

# NOTE: ✔ USEFUL WHEN YOU NEED NAMED ACCESS TO OBJECT.

for Technoloy ,Technoloy_Methods in objects.items():
    print(f'{Technoloy}:{Technoloy_Methods.run()}')
# -----------------------------------------------------------------------------------------------------------------------------

# Set (Unique Objects, Unordered)
class Bird:
    def sound(self):
        return "Bird: Chirping"

class Dog:
    def sound(self):
        return "Dog: Barking"

animals = {Bird(), Dog()}

for animal in animals:
    print(animal.sound())  
    
# ✔ STORES UNIQUE OBJECTS AND IS UNORDERED.
# ✔ NO DUPLICATE INSTANCES ALLOWED.

# -----------------------------------------------------------------------------------------------------------------------------

# Tuple (Immutable Collection of Objects)
class Pen:
    def write(self):
        return "Pen: Writing smoothly"

class Keyboard:
    def write(self):
        return "Keyboard: Typing fast"

objects = (Pen(), Keyboard())  # Tuple of objects

for obj in objects:
    print(obj.write())  
# ✔ TUPLES ARE FIXED (immutable), MEANIN YOU CAN't MODIF THEM AFTER CREATION.