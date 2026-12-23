Rows = int(input('Enter no. of rows:'))

a = Rows - 1 # for space
# First way to solve the problem
for row in range(1,Rows+1):
    for items in range(row,row+1):
        if items!=Rows:
            print(' '*a+'* '*items)
        else:
            print("* "*items)
        a=a-1
        
# second way to solve a problem
for row in range(1,Rows+1):
    print(' '*(Rows-row) + '* '*row)
    