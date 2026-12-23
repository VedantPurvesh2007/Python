"""
FILE: 01_dynamic_methods.py
CONCEPT: Monkey Patching & Dynamic Class Modification
GOAL: Understanding how to attach functions to classes at runtime.
"""


class A:
    """Empty class template acting as a container."""

    pass


# --- 1. DEFINE INDEPENDENT FUNCTIONS ---
# These functions are currently floating in the global scope.
# They are NOT yet connected to class A.


def external_constructor(self, name):
    # This logic is intended to run at "Birth" (Creation).
    self.name = name


def external_method(self, hobby):
    # This logic is intended to run during "Life" (Usage).
    # It acts as a tool to modify the object later when needed to use.
    self.hobby = hobby


# --- 2. WIRING THE CLASS (THE MAGIC) ---

# WIRING 1: The Automatic Hook (__init__)
# We assign 'external_constructor' to the RESERVED name '__init__'.
# LOGIC: Python engine automatically looks for '__init__' when A() is called.
# RESULT: This effectively becomes the Class Constructor.
A.__init__ = external_constructor

# WIRING 2: The Manual Button (M)
# We assign 'external_method' to a CUSTOM name 'M'.
# LOGIC: Python treats 'M' as a standard attribute. It waits for a manual call.
# RESULT: The object now has a new regular manual tool called 'M' to use anytime in multiple reference variable of object .

A.M = external_method  # if you think this lines create object then NO! It just wired the connection with class 'A',Basically we are creating variable which stores setup_data from there we can access the new external function or method.


# --- 3. EXECUTION & BEHAVIOR ---

# STEP A: Object Creation (Triggers WIRING 1)
# The string 'VEDANT' is passed to A(), which passes it to __init__ (external_constructor).
# If we didn't map __init__ above, this line would fail (arguments not accepted).
my_obj = A("VEDANT")

# STEP B: Manual Modification (Triggers WIRING 2)
# We use the object variable 'my_obj' to locate the method 'M'.
# We must call this explicitly to add the 'hobby' attribute.
# Before this line runs, 'my_obj.hobby' DOES NOT EXIST.
my_obj.M("LIVING IN PEACE..")

# STEP C: Verification
# Accessing attributes directly from the object storage.
print(f"Identity: {my_obj.name}")  # Set by WIRING 1
print(f"Activity: {my_obj.hobby}")  # Set by WIRING 2
