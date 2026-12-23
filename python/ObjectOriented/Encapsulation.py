# NOTE:🎯 Logic Behind Using Same Name for Getter & Setter with @property
# ✅ Idea:
# In Python, @property makes a method behave like an attribute.

# When you write:
# p.age = 20
# Python looks for:

# a getter named age (for reading),

# and a setter named age (for writing).

# Both are treated as one single "virtual attribute" —
# so the name must match to keep that link.


class AIModel:
    def __init__(self, name, accuracy):
        self.__name = name        # Private attribute
        self.__accuracy = accuracy  # Private attribute

    # Getter method for accuracy
    @property
    def accuracy(self):
        return self.__accuracy

    # Setter method for accuracy
    @accuracy.setter
    def accuracy(self, value):
        if value < 0 or value > 100:
            print("❌ INVALID ACCURACY! Must be between 0-100.")
        else:
            self.__accuracy = value

# Create Object
model = AIModel("VisionAI", 85)

# 🎯 WHY ENCAPSULATION?
# You don't allow direct access like:
# model.__accuracy = 100  # ❌ Not allowed 
# Instead, you force people to use:
# model.accuracy          # ✅ Getter
# model.accuracy = value  # ✅ Setter
# This is encapsulation — data is protected and accessed only via methods.

print(model.accuracy)      # Accessing via getter
model.accuracy = 105       # Invalid input (setter handles it)
model.accuracy = 90        # Valid input (setter updates)
print(model.accuracy)      # Final value after update

# ✅ IN SIMPLE WORDS:
# Encapsulation = hiding data + providing controlled access via methods

# Encapsulation provides data security - it hides the internal state of objects

# and forces external code to interact with objects through well-defined interfaces.

# This creates more maintainable and robust code since internal implementation 

# can change without affecting code that uses the class.
