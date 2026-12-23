"""
*
* *
* * *            <-- STRAIGHT TRIANGLE 
* * * *
"""

rows = int(input("ENTER NUMBER OF ROWS:"))

for no_of_items_in_row in range(1, rows + 1):
    for no_of_items_in_line in range(no_of_items_in_row):
        print("*", end=" ")
    print()

# ----------------------------------------------------------------------------------------------------------------

"""
* * * *
* * *             <-- OPPOSITE TRIANGLE
* * 
*
"""

ROWS=int(input("ENTER NUMBER OF ROWS U WANT:"))

for row in range(ROWS,0,-1):
    for items in range(row):
        print('*',end=' ')
    print()
    
