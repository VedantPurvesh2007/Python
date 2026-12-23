'''
* * * * * *
 * * * * * 
  * * * *  
   * * *
    * *
     *      
'''
Rows = int(input('Enter no. of rows:'))

for row in range(Rows,0,-1):
    if Rows == row:
        print('* '*Rows)
    else:
        print(' '*(Rows-row)+'* '*row)

for row in range(2,Rows+1):
    if Rows == row:
        print('* '*Rows)
    else:
        print(' '*(Rows-row)+'* '*row)


