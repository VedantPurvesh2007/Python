'''
Understanding Method Resolution Order (MRO) and Resolving Ambiguity..

When multiple inheritance is involved, Python follows a specific order to resolve methods. This order is determined using the C3 Linearization (MRO algorithm).

How MRO Works?

Python follows these rules when determining the MRO:

It looks first in the child class.

Then, it searches from left to right in parent classes.

If the method isn't found, it checks the object class (base class of all classes in Python). -> NOTE:{ I HAVE SKIP THIS 
OBJECT PASS I HAVE NOT UNDERSTAND IT.. }


'''

# Explanation:

# D inherits from B and C, both of which inherit from A.

# super().greet() follows MRO instead of calling the direct parent.

# Key Feature: super() does NOT directly call the parent class but moves to the next in MRO.



# Example of MRO Using super() to Avoid Ambiguity

class A:
    def greet(self):
        print("Hello from A")

class B(A):
    def greet(self):
        super().greet()  # Calls next in MRO instead of directly calling 'A' WHICH IS 'C'
        print("Hello from B")

class C(A):
    def greet(self):
        super().greet()
        print("Hello from C")

class D(B, C):
    def greet(self):
        super().greet()
        print("Hello from D")

d = D()
d.greet()
print(D.__mro__)  # Prints the method resolution order

'''
Output:

Hello from A
Hello from C
Hello from B
Hello from D
'''
