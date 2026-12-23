class Test:
    @staticmethod
    def show():
        print("I'm a static method!")

# Access without object
Test.show() # IF METHOD IS SAME FOR ALL OBJECTS THEN BY PROPORTIONALLY IS ACCESSIBLE WITH THE CLASS NAME..

# Access using object (still works the same)
obj1 = Test()
obj2 = Test()
obj1.show()
obj2.show()

# FOR STATICE-METHODS TO ACCESS IT WE NO NEED OBJECTS LIKE U CAN ACCESS WITH CLASS NAME 
# IT’S JUST A UTILITY FUNCTION PLACED INSIDE A CLASS FOR LOGICAL GROUPING.