"""
FILE: 02_Challenges.py
TASK: Predict the output or find the Error in these scenarios.
"""


class B:
    pass


def setup_data(self, value):
    self.data = value


# --- CHALLENGE 1: The "Name Game" ---
# QUESTION: We attach 'setup_data' to 'B' but use a custom manual(method tool to add anytime in reference variable of object) as name of 'START'.
# Does 'obj = B(100)' work? Why or why not?

B.START = setup_data  # if you think this lines create object then NO! It just wired the connection with class 'B',Basically we are creating variable which stores setup_data from there we can access the new external function or method.


# UNCOMMENT TO TEST:
obj = B(100)
# print(obj.data)

# YOUR ANSWER HERE:
# ____________________________________________________________________________________________________________________________________________________
# -> It will not work because 'setup_data' it not stored or attached with  __init__ where if you pass B(100) will work automatically and also, there is not any parameter constructor who is attached with class 'B' to run by passing any value from argument..
# ____________________________________________________________________________________________________________________________________________________

# --- CHALLENGE 2: The "Missing Link" ---
# QUESTION: We create the object first, THEN attach the method.
# Does the object 'x' see the new method 'process'?

x = B()  # Object created empty


def logic(self):
    print("Logic Running..")


B.process = logic  # Attaching to Class AFTER object creation

# UNCOMMENT TO TEST:
# x.process() # This now process is like a button for object to call logic

# YOUR ANSWER HERE:
# ____________________________________________________________________________________________________________________________________________________

# YES! It will work, because that does not matter when you define the method just matters is how you are wiring new external method with object variable and that timing of execution with line matters.If you wired or link new external method before defining method then it will 'CRASH' for sure!

# And the main reason to not 'CRASH' is python read line by line...
# ____________________________________________________________________________________________________________________________________________________


# --- CHALLENGE 3: The "Self" Conflict ---
# QUESTION: We try to access 'x.data' without calling the method first.
# What happens?

B.fill = setup_data  # if you think this lines create object then NO! It just wired the connection with class 'B',Basically we are creating variable which stores setup_data from there we can access the new external function or method.

y = B()  # This line will create object

# UNCOMMENT TO TEST:
# print(y.data)
# y.fill(500)

# YOUR ANSWER HERE:
# ____________________________________________________________________________________________________________________________________________________

# print(y.data)
# y.fill(500)
# It will not work due to lack of timing with execution , means it's okay to print 'data' but, at the timing of printing 'data' is wrong because at that time 'data' attribute is not holding anything because in above code there is not any single line is passing value to that function..

# solution :- Change the timing of execution first pass the value and then try to print in this way..
# y.fill(500)
# print(y.data)
# ____________________________________________________________________________________________________________________________________________________
