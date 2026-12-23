"Polymorphism is a system where different classes use the same method name, so they can all be controlled from one 'Hub' just by passing the object as an argument."

# The "Hub" Visualization
# Let’s align your "Hub" idea with a final, simple code example.

# Imagine a "Cleaner" Hub. This hub doesn't care what it's cleaning; it just tells the object to clean().


# --- THE CLASSES (All have the SAME method name) ---
class Car:
    def clean(self):
        print("🛞 Washing tires and waxing the body...")


class House:
    def clean(self):
        print("🧹 Sweeping floors and dusting windows...")


class Dog:
    def clean(self):
        print("🧼 Giving a bath and brushing fur...")


# --- THE HUB (One place that controls everything) ---
def cleaning_hub(any_object):
    # This is the "Hub". You pass the object here as an argument.
    any_object.clean()


# --- USING THE SYSTEM ---
my_car = Car()
my_house = House()
my_dog = Dog()

# We pass different objects into the SAME Hub
cleaning_hub(my_car)
cleaning_hub(my_house)
cleaning_hub(my_dog)

# Why this "Hub" is the secret:
# If you look at the cleaning_hub function, it is tiny. It only has one line: any_object.clean().

# The Hub is consistent: It never changes.

# The Objects are different: They each have their own version of clean().

# The Argument is the key: By passing the object into the hub, you are telling the hub, "Use your standard command on this specific thing."

# The "Aha!" Summary
# You’ve got it. Don't worry about "interfaces" or "abstraction" right now.

# Just remember: Polymorphism = Same Method Names + A Central Hub. As long as you give your classes methods with the same name, you can build a "Hub" (a function or a loop) that handles all of them without needing to know which one is which.
