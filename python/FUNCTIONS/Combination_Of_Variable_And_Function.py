# 🔹 Storing Classes and Functions in Variables (First-Class Objects in Python)
# In Python, everything is an object—including classes and functions.
# This means we can store them in variables, pass them as arguments, and return them from functions.

# 1️⃣ Storing a Function in a Variable
# You can assign a function to a variable and call it using that variable.

def greet():
    print("Hello, World!")

# Assign function to a variable
greeting = greet

# Call function using the variable
greeting()  # Output: Hello, World!
# ✅ greet is stored in greeting, and we can call it like a normal function.

# ----------------------------------------------------------------------------------------------------------------------

# 2️⃣ Storing a Class in a Variable
# You can store a class in a variable and create objects from it.

class Animal:
    def speak(self):
        print("Animal speaks!")

# Assign class to a variable
A = Animal

# Create an object using the variable
obj = A()
obj.speak()  # Output: Animal speaks!
# ✅ 'A' acts like Animal because it stores the class itself.

# ----------------------------------------------------------------------------------------------------------------------

# 3️⃣ Storing Functions in a Dictionary
# We can store multiple functions in a dictionary and call them dynamically.

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

# Store functions in a dictionary
operations = {"sum": add, "minus": subtract}

# Call functions using dictionary keys
print(operations["sum"](5, 3))    # Output: 8
print(operations["minus"](5, 3))  # Output: 2
# ✅ This helps when selecting functions dynamically.

# ----------------------------------------------------------------------------------------------------------------------

# 4️⃣ Passing Functions as Arguments
# You can pass a function to another function.

def execute(func):
    func()  # Calling the passed function

def hello():
    print("Hello from function!")

execute(hello)  # Output: Hello from function!
# ✅ hello is passed as an argument and executed inside execute().

# ----------------------------------------------------------------------------------------------------------------------

# 5️⃣ Returning Functions from Functions
# Functions can return other functions.
def outer():
    def inner():
        print("Inside inner function")
    return inner  # Returning function

func = outer()  # `func` now holds `inner`
func()  # Output: Inside inner function
# ✅ func() calls the inner function returned by outer().
func()

# ----------------------------------------------------------------------------------------------------------------------

# 🛠 Summary
# Functions and classes can be stored in variables.

# Functions can be stored in lists, dictionaries, and passed as arguments.

# Functions can return other functions.

# This concept is useful in dynamic programming, decorators, and functional programming. 🚀