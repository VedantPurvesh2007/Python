import math
numbers=[1,2,3,4,5]

print(numbers)
for sq_number in numbers:
    sq_number=math.pow(sq_number,2)
    print(sq_number)
    
# SO, THE FLOW OF LOOP IS FROM TAKING FIRST LEVERAGE OF _iter_() METHOD AND FETCHING THE VALUE FROM numbers <- WHICH 
# LIST THIS IS FROM _next_() METHOD AND THEN ASSIGN BY in <- KEYWORD TO LOOP VARIABLE.
# THEN TEMPORARY VALUE GET ASSIGN TO LOOP VARIABLE FROM THIS LINE -> sq_number=math.pow(sq_number,2)
# AND, AGAIN _next_() WILL PUT THE ORIGNAL VALUE FROM LIST TO LOOP VARIABLE..