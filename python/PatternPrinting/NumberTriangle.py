"""
1
1 2
1 2 3               <-- NORMAL NUMBER TRIANGLE 
1 2 3 4
"""

ROWS = int(input("ENTER NUMBER OF ROWS U WANT FOR (NORMAL NUMBER TRIANGLE):"))

for row in range(1, ROWS + 1):
    for items in range(1, row + 1):
        print(items, end=" ")
    print()


# -----------------------------------------------------------------------------------------------------------------
"""
1
1 3
1 3 5               <-- ODD NUMBER TRIANGLE
1 3 5 7
"""

ROWS = int(input("ENTER NUMBER OF ROWS U WANT FOR (ODD NUMBER TRIANGLE):"))

for row in range(1, ROWS + 1):
    for items in range(1, row * 2, 2):  # multiple 2 because to mange the last items range in second loop.
        print(items, end=" ")

    print()


# -----------------------------------------------------------------------------------------------------------------

"""
2
2 4
2 4 6               <-- EVEN NUMBER TRIANGLE
2 4 6 8 
"""

ROWS = int(input("ENTER NUMBER OF ROWS U WANT FOR (EVEN NUMBER TRIANGLE):"))

for row in range(1, ROWS + 1):
    for item in range(2, (row * 2)+1, 2):
        print(item, end=" ")
    print()
