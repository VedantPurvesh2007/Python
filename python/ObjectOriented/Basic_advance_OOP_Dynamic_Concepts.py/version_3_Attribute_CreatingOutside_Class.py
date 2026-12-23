# Version 3: QUESTION: If I write 'class Empty: pass' with NO constructor, why doesn't Python crash when I call 'obj = Empty()'? Who handles the creation?

# Version 3: The "Invisible Safety Net" (Inheritance from Object)


class A(object):
    # NOTE: In Python 3, every class you make is automatically a child of the master class called object.When you write class A: pass, Python secretly reads it as..
    # class A(object):
    #    pass
    # The built-in object class has a basic, empty __init__ method inside it.
    pass


obj = A()

print("Object created successfully:", obj)


"""
-------------------------------------------------------------------------
SHORT SUMMARY: HOW IT WORKS
-------------------------------------------------------------------------
1. The "Grandparent" Rule:
   Every class automatically is a child of the master class 'object'.
   'class A:' is secretly read as 'class A(object):'.

2. The Lookup Chain:
   Python checks the Child first. If no __init__ is found, it climbs up 
   to the Parent (object) and uses its default empty __init__.

3. Is it Hardcoded?
   YES! The 'object' class is built into Python to ensure every class 
   can be instantiated, even if empty.
-------------------------------------------------------------------------
"""

# PROOF: We can actually see the connection
print("\n--- STEP 2: Proof of Inheritance ---")
print(f"Who is the parent of Empty? -> {A.__bases__}")
# Output: (<class 'object'>,)
