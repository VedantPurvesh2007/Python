# Understanding Python Decorators

# A decorator is a function that takes another function as an argument and extends its behavior
# without explicitly modifying the function itself. Think of it as "wrapping" a function.

# First, let's create a simple decorator
def my_decorator(func):
    # This is the wrapper function that will modify our original function's behavior
    def wrapper():
        print("Something is happening before the function is called")  # This runs before
        func()  # This calls our original function
        print("Something is happening after the function is called")   # This runs after
    return wrapper  # Return the wrapper function

# Here's a simple function we want to decorate
@my_decorator  # This is the same as saying: greet = my_decorator(greet)
def greet():
    print("Hello, World!")

# Let's create another decorator that measures execution time
import time

def measure_time(func):
    def wrapper():
        start_time = time.time()  # Get start time
        func()                    # Run the function
        end_time = time.time()    # Get end time
        print(f"Function took {end_time - start_time:.4f} seconds to run")
    return wrapper

# Using multiple decorators
@measure_time
@my_decorator
def slow_function():
    time.sleep(1)  # Simulate a slow operation
    print("I am a slow function")

# Example with decorator that accepts arguments
def repeat(times):
    def decorator(func):
        def wrapper():
            for _ in range(times):
                func()
        return wrapper
    return decorator

# Using decorator with arguments
@repeat(times=3)
def say_hello():
    print("Hello!")

# Main execution
if __name__ == "__main__":
    print("=== Basic Decorator Example ===")
    greet()  # This will run with the decorator
    
    print("\n=== Multiple Decorators Example ===")
    slow_function()
    
    print("\n=== Decorator with Arguments Example ===")
    say_hello() 