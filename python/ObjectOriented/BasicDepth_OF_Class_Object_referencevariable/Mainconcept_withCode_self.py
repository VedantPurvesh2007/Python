# FILE: main.py
# DESCRIPTION: Practical application of isinstance() and Memory Keys.
# CONCEPTUAL LINK: Refer to 'theory_of_memory.md' for the 'Registry' logic.


class Car:  # Class is a blueprint/template used to create multiple objects
# (separate memory addresses/instances).
#
# The class mainly defines structure and behavior.
# It usually does not store personal object data
# (except class attributes which are shared).
#
# Using this template, multiple objects can be created,
# and each object can store different data independently
# according to need.
    def __init__(self, brand):
        # Python automatically sends the current object to 'self'.
        # 'self' then refers to that specific object (memory address/instance).
        # Using self.attribute(brand variable or any other) stores data inside that particular object variable only.
        self.brand = brand
        
        
         # LEFT SIDE 'self'
        # Store local variable 'brand' into current object's variable.
        # Works whether object variable already exists or not.
        # self.brand = brand

        # RIGHT SIDE 'self'
        # brand = self.brand
        # Read existing value from current object's variable
        # and store temporarily into local variable 'brand'.
        # Fails if object variable does not already exist.

        # BOTH LEFT + RIGHT 'self'
        # self.brand = self.brand
        # RIGHT -> Read existing object value first.
        # LEFT -> Store value again into same object variable.
        # Fails if value does not already exist.
        

# 1. CREATING THE COPIES (Memory Keys)
# These are unique blocks of RAM created copies from the Master Template
key_1 = Car("Tesla")
key_2 = Car("BMW")

# 2. TO CHECK 
# syntax with explanation (isinstance(parameter 1(reference_variable of object) , parameter 2(name of class)))

# Parameter 1: The 'Label' (key_1) which holds the memory address.
# Parameter 2: The 'Registry' (Car) which holds the list of valid addresses.

# The 'Car' Class is a Manager that holds three things in its folder:
# 1. IDENTITY: The name 'Car' (so Python knows which registry this is).
# 2. STRUCTURE: A 'Zero-Data' blueprint of methods/attributes (the empty slots).
# 3. REGISTRY: A list of memory addresses for every 'Copy' created from this folder.
if isinstance(key_1, Car):
    print(
        f"VALID: Memory Address {id(key_1)} is registered to class 'Car'"
    )  # id will give exact address of copied class, memory address which  we say object..

# 3. THE DRAWBACK OF NO LABEL(reference variable)
# This creates a copy and checks it, but since there is no Label (variable),
# the memory address is lost forever after this line.
print(f"Untraceable Check: {isinstance(Car('Ford'), Car)}")

# NEXT STEP: Check 'theory_of_code.md' to see why 'key_1' and 'key_2'
# are different even though they come from the same Class.
