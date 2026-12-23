# Version 1 :Creating external constructor and external function attribute outside the class

# Version 2 which asked and solves about this question -> what if having constructor already in class and add extranal constructor with attached with __init__ ? on file version_2_Attribute_CreatingOutside_Class.py

# and if wanted to know about
# QUESTION: If I write 'class Empty: pass' with NO constructor, why doesn't Python crash when I call 'obj = Empty()'? Who handles the creation? on file 
# version_3_Attribute_CreatingOutside_Class

class A:
    pass


# CONSTRUCTOR OUTSIDE CLASS
def CONSTRUCTOR(self, name):
    self.name = name


def METHOD(self, hobby):
    self.hobby = hobby


A.__init__ = CONSTRUCTOR 

A.M = METHOD  # if you think this lines create object then NO! It just wired the connection with class 'A',Basically we are creating variable which stores setup_data from there we can access the new external function or method.


# IF DOUBT FROM LINE 13 TO LINE 24  WE ANY..? THEN WALKTHROUGH manualguide.txt YOU'LL GET CLEAR IN WHICH FILE YOU NEED TO GO AND ALL..


instance_var = A("VEDANT")

print(instance_var.name)
isinstance.M("LIVING IN PEACE..")
print(instance_var.hobby)
