# You will only get when you gothrough previous experiment.
# Solution of Experiment_3 on Experiment_4

try:
    x = int(input("What's x is:"))
except ValueError:
    print("x is not integer!")
else:
    print(f"x is ->", x)

# we not put, print statement because according to exception genric principal that in try block we supposed to write those line only which might have to face to handle error. - The detail talked in Experiment_1_2.py file in Exception folder about this print() func..

# so, proposed to forwar what's new in Experiment_4 which is print() we find on else statement what's problem this is solving and why we not put print() function without else with rest of the code and what's problem is happening with it, is explain in Experiment_3.py..

# Here test 1:
# test 1: in console
# -> What's x is: 50
# output(accroding to print() in code): x is -> 50.
# Here in test 1: flow is when input is '50' then int() convert in integer and copied(store) in 'x' successfully and 'else'-rule only runs here 'except block' when not runs , and that's the obvious reason know because it's like 'try block' : means try to run as of above instruction {x = int(input("What's x is:"))} means like normal line of code how we write code usally 'try' is like that here.. just additional feature that what if goes wrong then go tp 'except block' and execute it or else run 'else block'..


# Problem and understand what can be the more improved version of this above code?
# -> First will understand what's here happening if we put '50' as an input it works good! , when if we put 'cat' or any other 'non-integer' value then first exception handling which we created that runs then in else message comes that 'x is not defining' and it will then quite the whole program , so if try to look at the problem that we are eventually rejecting the input from user and quite the program so, user not even getting one chance to attempt again or try again.. <- This where the problem 

# solution..
# what if we try to put prompt again and again of this -> {What's x is:} in console till not getting the integer value and also instruct with 'exception message' which are handling in except block..
# So, imagine the flow is like if i put ' x is: cat' then the further move is like 'x is not integer!' <- which will come from exception handling block and then again user will get a chance to re-enter which is this -> {What's x is:}

# Done in experiment_5.py file of Exception folder 