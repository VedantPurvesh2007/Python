import math
'''
*        *  
**      **  
***    ***  
****  ****  
**********  THIS LOGIC FOR ONLY '10' FOR THIS MOMENT..
****  ****  
***    ***  
**      **  
*        *
'''

ROWS = 10

ROWS = 10
for row in range(1, ROWS + 1):
    if row <= ROWS // 2:
        print('*' * row + ' ' * (2 * (ROWS // 2 - row)) + '*' * row)
    else:
        a = ROWS - row
        print('*' * a + ' ' * (2 * (ROWS // 2 - a)) + '*' * a)


