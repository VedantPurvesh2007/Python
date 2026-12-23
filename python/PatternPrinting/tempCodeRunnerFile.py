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