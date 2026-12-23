import math

'''
* * * * * *
 * * * * * 
  * * * *
   * * *
    * *
     * 
    * *
   * * *
  * * * *
 * * * * *    
* * * * * * 
'''


ROWS=int(input('GIVE NUMBER OF ROWS:'))

# FIRST HALF TO PRINT THIS..
''' 
* * * * * *
 * * * * * 
  * * * *
   * * *
    * *
     *
'''

for row in range(ROWS,0,-1): # Add -1 to travel backward , because its actual move is on , so we have to instruct to travel in backward path..
    if row==ROWS:
        print('* '*(row))
    else:
        print(' '*(ROWS-row)+'* '*(row))
        

# SECOND HALF TO PRINT THIS..
'''    
    * *
   * * *
  * * * *
 * * * * *    
* * * * * * 
'''

for row in range(2,ROWS+1):
    if row==ROWS:
        print('* '*(row))
    else:
        print(' '*(ROWS-row)+'* '*(row))