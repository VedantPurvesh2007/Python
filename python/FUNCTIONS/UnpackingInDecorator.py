# NORMAL UNPACKING AND PACKING SCRIPT
def DECORATOR(func):
    def INNER(*f):
        print('CALCULATE BEGIN..')
        result=func(*f)
        print('RESULT -> ',result)
        print('CALCULATE DONE..')
    return INNER
    

@DECORATOR
def CALCULATOR(f,t):
    return f*t

CALCULATOR(3,6) # WE HAVE TO CALL WITH ARGUMENT IF ARGUMENT IS NOT PRESENT IT WILL CALL DIRECTLY WITH @DECORATOR..

# ------------------------------------------------------------------------------------------------------------

# WITH LIST UNPACKING SCRIPT

def DECORATOR(func):
    def INNER(*f,):
        print('CALCULATE BEGIN..')
        result=func(*f)
        print('RESULT -> ',result)
        print('CALCULATE DONE..')
    return INNER
    
@DECORATOR
def CALCULATOR(*f):
    return f[0] * f[1]

# Different ways to call with unpacking
numbers = [3, 6]  # Using list
CALCULATOR(*numbers)

# You could also use:
numbers_tuple = (3, 6)  # Using tuple
CALCULATOR(*numbers_tuple)

# Or even:
numbers_set = {3, 6}  # Using set
CALCULATOR(*numbers_set)


# ------------------------------------------------------------------------------------------------------------

# WITH TUPLE UNPACKING SCRIPT

def DECORATOR(func):
    def INNER(*f,):
        print('CALCULATE BEGIN..')
        result=func(*f)
        print('RESULT -> ',result)
        print('CALCULATE DONE..')
    return INNER
    
@DECORATOR
def CALCULATOR(*f):
    a, b = f  # Tuple unpacking - this is equivalent to: a = f[0], b = f[1]
    return a * b

CALCULATOR(3, 6)

# ------------------------------------------------------------------------------------------------------------

# WITH DICTIONARY..

def DECORATOR(func):
    def INNER(**f):
        print('CALCULATE BEGIN..')
        result=func(**f)
        print('RESULT -> ',result)
        print('CALCULATE DONE..')
    return INNER

dict={'n1':3,'n2':6}

@DECORATOR
def CALCULATOR(**f):
    return dict['n1']*dict['n2']

# CALCULATOR(dict) # When you call CALCULATOR(dict), you're passing a single positional argument

CALCULATOR(**dict) # **f in the function definition means "collect keyword arguments into a dictionary"

# To convert a dictionary into keyword arguments, you need to use the ** unpacking operator


# Think of it this way:
# dict = {'n1':3, 'n2':6} is a dictionary
# CALCULATOR(dict) passes the entire dictionary as a single argument
# CALCULATOR(**dict) unpacks into CALCULATOR(n1=3, n2=6) WILL THIS DO IT 'NO' BECAUSE IN A PARAMETER CALCULATOR(dict) -> WHICH IS 
# REGULAR PARAMETER IS PRESENT..


# ------------------------------------------------------------------------------------------------------------


def DECORATOR(func):
    def INNER(*f,):
        print('CALCULATE BEGIN..')
        result=func(*f)
        print('RESULT -> ',result)
        print('CALCULATE DONE..')
    return INNER
    
SETS={3,6}
@DECORATOR
def CALCULATOR(*f):
    a, b = f  # Tuple unpacking - this is equivalent to: a = f[0], b = f[1]
    return a * b

CALCULATOR(3, 6)