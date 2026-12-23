# NOTE:🎯 Logic Behind Using Same Name for Getter & Setter with @property
# ✅ Idea:
# In Python, @property makes a method behave like an attribute.

# When you write:
# p.age = 20
# Python looks for:

# a getter named age method (for reading) 

# and a setter named age method (for writing).

# Both are treated as one single "virtual attribute" —
# so the name must match to keep that link.
class Robot:
    def __init__(self, model, battery_level):
        self.__model = model              # Private attribute
        self.__battery_level = battery_level  # Private attribute

    # Getter for model
    @property
    def model(self):
        return self.__model

    # Setter for model
    @model.setter
    def model(self, value):
        if len(value.strip()) == 0:
            print("❌ Model name cannot be empty!")
        else:
            self.__model = value

    # Getter for battery_level
    @property
    def battery_level(self):
        return self.__battery_level

    # Setter for battery_level
    @battery_level.setter
    def battery_level(self, value):
        if value < 0 or value > 100:
            print("❌ Battery level must be between 0-100.")
        else:
            self.__battery_level = value

# Create Object
r = Robot("AI-X1", 75)

# Access via Getter
print(r.model)           # 🧠 Shows robot model
print(r.battery_level)   # 🔋 Shows battery level

# Update via Setter
r.model = ""             # ❌ Invalid model (empty)
r.battery_level = 150    # ❌ Invalid battery (too high)
r.battery_level = 85     # ✅ Valid battery update

# Final Values
print(r.model)
print(r.battery_level)

# ✅ NOTE: IN SIMPLE WORDS:
# Encapsulation = hiding data + providing controlled access via methods
# whether through @property and @setter.
# Here: Model and Battery are both protected!
