# Experiment 1: If i do this and by any chance user fails to give integer value this will produce {ValueError} and return an error which supposed to not solve or understand by use..

# Uncomment to execute
# X = int(input("What's x is:"))
# print(X)

# Experiment 2: solution of {Experiment 1}

# what if like we supposed to know that might this {X = int(input("What's x is:"))} will return an error so what if we put on try-except block where we write the code of that line 'only' who might feels that this line will produce runtime error and also handles the error message to become more personalized where users will feel okay to fixed there mistake without any burden...

try:
    X = int(input("What's x is:"))
    print("x is ->", X)
except NameError:
    print("x is not integer!")

# This is how we gonna fixed the problem of experiment 1. where we handle the line error that might occur with more organic message for user to fix it..

# Question might occur that to except the error in 'except block' does we need to know that any specific line will produce any specific kind of error? like above we recoginze that okay this specific line {X = int(input("What's x is:"))} will might produce 'ValueError'.

# -> ANS. SO, yes! we have to know what kind of error we need to except in 'except block' because there are so many Error is present for different logic of line, like this above line {X = int(input("What's x is:"))} is aligned with ValueError because in simple 'x' is accepting integer value so one NOTE: That we can't except anything in except block like instead of VlaueError if we except NameError will not work although that kind of logic line is through the error of NameError.

# Small Promblem in Experiment 2.

# The generic principal of exception handling is we handle only those line that might through error so, like try block is just for most specific that exact essential lines will create problem. So, we try to handle that only..
# So, in above try block the one line that will not through error any how like if it's above line successfully run then print function will print perfectly, and if it's above line does gets failed then it going to directly handled by except block, "so according to genric principle"-rule we need to remove that line although it's not have any problem in place.. in Experiment 3 in {Experiment_3.py} file in Exception folder.
