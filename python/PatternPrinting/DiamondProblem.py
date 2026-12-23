'''The Diamond Problem in Multiple Inheritance

A classic issue in multiple inheritance is the Diamond Problem, where a method appears in multiple inheritance paths.'''

# Example: Diamond Problem

class A:
    def greet(self):
        print("Hello from A")

class B(A):  #   A  
    pass     #  / \  
             # B   C  

class C(A):  #  \ /  
    pass     #   D  

class D(B, C):  # MRO: D → B → C → A
    pass

d = D()
d.greet()  # Calls greet() from A due to Method Resolution Order (MRO)
print(D.__mro__)  # Displays the method resolution order


'''
Output:

Hello from A
(<class '__main__.D'>, <class '__main__.B'>, <class '__main__.C'>, <class '__main__.A'>, <class 'object'>)'''

# Explanation:

# D inherits from both B and C, which both inherit from A.

# A.greet() is called only once due to MRO, preventing duplicate execution.

# MRO resolves ambiguity by ensuring that A is not executed twice.

# Conclusion

# Multiple inheritance allows a class to inherit from more than one parent.

# Python resolves method calls using Method Resolution Order (MRO).

# super() ensures correct method execution by following MRO instead of directly calling a parent class.