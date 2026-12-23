# PARAMETER -> IS A PLACEHOLDER OF VALUES COMES FROM WHERE THE FUNCTION GET CALLS.

# ARUMENTS -> FROM WHERE THE ACTUAL VALUES GETS PASS.

'''
1.POSITIONAL ARGUMENTS
2.KEYWORD ARGUMENTS
3.DEFAULT ARGUMENTS.
'''

# 1.POSITIONAL ARGUMENTS

def greet(name,city):
    print(f'Hello {name} in {city}')
    
greet('VEDANT','CITY') # THIS IS CALLED POSITIONAL ARGUMENT.

# -----------------------------------------------------------------------------------------------------------
# 2. KEYWORD ARGUMENTS

def greet(name,city):
    print(f'Hello {name} in {city}')
    
greet(name='VEDANT',city='MUMBAI') # IN KEYWORD ARGUMENTS WE NEED TO KNOW THE EXACT PARAMETER NAMES

# -----------------------------------------------------------------------------------------------------------

# 3. DEFAULT ARGUMENTS

def greet(name='VEDANT',city='BANGALORE'): # THIS IS DEFAULT PARAMETER BUT, IF ARUGEMENT IS PASSED THEN IT WILL REPLACE BY THAT..
    print(f'Hello {name} in {city}')
    
greet(name='VEDANT',city='MUMBAI') # LIKE THIS IT WILL REPLACE BY DEFAULT PARAMETERS..