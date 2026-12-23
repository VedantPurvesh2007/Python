# Example: Multiple Inheritance with Ambiguity

class Parent1:
    def show(self):
        print("Parent1 method")

class Parent2:
    def show(self):
        print("Parent2 method")

class Child(Parent1, Parent2):
    pass

c = Child()
c.show()  # Ambiguity: Which parent's method should be called? -> SO, THE SOLUTION OF THIS PROBLEM IS IN 'MRO FILE' -> GO ,CHECK IT OUT..

