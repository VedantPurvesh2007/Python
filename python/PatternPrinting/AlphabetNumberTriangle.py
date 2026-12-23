"""
1
A B
1 2 3
A B C D             <-- ALPHABET + NUMBER MIX TRIANGLE
1 2 3 4 5
"""

ROWS = int(input("Enter no. of rows:"))

# First solution..

for row in range(1, ROWS + 1):
    if row % 2 == 0:
        for alphabet in range(1, row + 1):
            alpha = chr(64 + alphabet)
            print(alpha, end=" ")
        print()
    else:
        for number in range(1, row + 1):
            print(number, end=" ")
        print()

# Second solution..

for row in range(1, ROWS + 1):
    for items in range(1, row + 1):
        if row % 2 == 0:
            alpha = chr(64 + items)
            print(f"{alpha}", end=" ")
        else:
            print(items, end=" ")
    print()
