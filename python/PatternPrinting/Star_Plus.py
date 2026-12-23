import math

"""
  *
  *
*****               <-- STAR-PLUS PATTERN.. 
  *
  *
"""

# First solution..
ROWS = int(
    input(
        "ENTER NUMBER OF ROWS FOR (STAR-PLUS PATTERN) (BUT TO NOTE) ->TRY TO ENTER ODD NUMBER FOR NICE PATTERN: "
    )
)

for row in range(1, ROWS + 1):
    for items in range(1, ROWS + 1):
        a = math.floor(
            ROWS / 2 + 1
        )  # WE USE math.floor BECAUSE IF WE JUST USE (ROWS / 2) + 1) OUTPUT WILL BE
        # -> 2.5 IN FLOAT BECAUSE SINGLE '/' IS FOR FLOAT AND DOUBLE '//' IS FOR INTEGER SO, I FOUND SIMILARITY
        # BETWEEN ->'//' & math.floor -> FOR THAT I USE math.floor.
        if items == a or row == a:
            print("*", end="")
        else:
            print(" ", end="")
    print()

# Second solution..
ROWS = int(input("Enter no. of rows:"))

middel = math.floor(ROWS / 2 + 1)

for row in range(1, ROWS + 1):
    if row != middel:
        # print(" " * (middal - 1)+'*'+" "* (middal - 1))
        print(" " * (middel - 1) + "*")
    else:
        print("*" * ROWS)

"""------------------------------------------------------------------------------------------------------------"""
"""
      *
      *
      *
* * * * * * *               <-- STAR-PLUS PATTERN WITH SPACE..
      *
      *
      *
    
"""
import math

ROWS = int(
    input(
        "ENTER NUMBER OF ROWS FOR (STAR-PLUS PATTERN) (BUT TO NOTE) ->TRY TO ENTER ODD NUMBER FOR NICE PATTERN: "
    )
)

for row in range(1, ROWS + 1):
    if row == math.floor((ROWS / 2 + 1)):
        print("* " * (ROWS))
    else:
        print(" " * (ROWS - 1), "*", sep="")
        """HERE WE USE sep FOR NO ADDITIONAL SPACE OCCUR BETWEEN THE TWO PARAMETERS"""
