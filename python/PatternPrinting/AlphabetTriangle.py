"""
A
A B
A B C               <-- ALPHABET TRIANGLE
A B C D
"""

ROWS = int(input("ENTER NUMBER OF ROWS U WANT FOR(ALPHABET TRIANGLE):"))

for row in range(0, ROWS):
    for item in range(65, 65 + row + 1):
        print(chr(item), end=" ")
    print()