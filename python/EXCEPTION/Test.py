try:
    input_number = int(input('ENTER A NUMBER:'))
    operation = 20 / input_number
    print(F'RESULT IS ..{input_number}')

except ZeroDivisionError:
    print("WARNING ! U CAN'T DIVIDE ANY NUMBER FROM ZERO !")
except ValueError:
    print('WARNING ! ENTER A VALID NUMBER !')

# ---------------------------------------------------------------------

import math

def sqrt():
    number = int(input("GIVE A NUMBER TO FIND IT'S SQRT:"))
    if number < 0:
        raise ValueError('SQUARE ROOT OF A NEGATIVE NUMBER IS NOT ALLOWED!')
    result = math.sqrt(number)
    print(F'SQRT IS {result}')
    
try:
    sqrt()
except ValueError as E:
    print('ERROR :',E)
    
# ---------------------------------------------------------------------

class ERROR(Exception):
    pass

try:
    number = int(input("GIVE A NUMBER TO FIND IT'S SQRT:"))
    if number < 0:
        raise ERROR('SQUARE ROOT OF A NEGATIVE NUMBER IS NOT ALLOWED!')
    result = math.sqrt(number)
    print(F'SQRT IS {result}')
    
except ERROR as e:
    print(f'WARNING ! {e}')