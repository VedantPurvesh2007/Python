"""
1 2 3 4
1 2 3 4
1 2 3 4
1 2 3 4
"""

rows = int(input("ENTER NUMBER OF ROWS:"))
for r in range(1, rows + 1):
    for items in range(1, rows + 1):
        print(items, end=" ")
    print()
