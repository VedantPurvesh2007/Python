import math

"""
      *
     * *
    * * *
   * * * *
  * * * * *
 * * * * * *
* * * * * * *               <-- DIAMOND PATTERN
 * * * * * *
  * * * * *
   * * * *
    * * *
     * *
      *
       
"""

ROWS = int(input("ENTER NUMBER OF ROWS:"))

""" THIS LOOP IS FOR FIRST HALF """
for row in range(1, ROWS + 1):
    if row == ROWS:
        print("* " * (ROWS))
    else:
        print((" " * (ROWS - row) + "* " * (row)))

''' THIS LOOP IS FOR SECOND HALF '''
for row in range(ROWS - 1, 0, -1):
    print(" " * (ROWS - row) + "* " * (row))
