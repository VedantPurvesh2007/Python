# You will only get when you gothrough previous experiment.
# Solution of Experiment_2 on Experiment_3

try:
    X = int(input("What's x is:"))
except ValueError:
    print("x is not integer!")

print("x is ->", X)

# Solution according to the generic principal of exception which is explain in File {Experiment_1_2.py} in Exception folder. now in this above code print is on left side rest of the code so, the impact of this at any how this print() statement will learn.

# test 1: in console
# -> What's x is: 50
# output(accroding to print() in code): x is -> 50.

# test 2:
# What's x is: cat
# x is not integer!
# Traceback (most recent call last):
#   File "c:\Users\vedant\Desktop\CS50 PYTHON\Cs50Python\Exception\Experiment_3.py", line 8, in <module>
#     print("x is ->", X)
#                      ^
# NameError: name 'X' is not defined

# Question why it comes the messy message if we have except block?
# Ans-> Becuase of print() func. what exactly happen when we put 'x is: cat' then what happens on right of equal side gets 'cat' as an value and int() func cannot convert it into int so, because this x is not evaluated and raises the error so, flow would be 'int' can't evaluated to 'cat' so instantly 'ValueError' occur and except block run and print the message in 'execpt' block and then till here becuase not evaluated 'x' is not have any value that means it not defined and eventually when cursor comes in 8th line of print statement then it through error which is 'x' is not defined!

# Solution of Experiment_3 on Experiment_4 file on folder Exception.
