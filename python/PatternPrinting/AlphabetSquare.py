'''
A B C D
A B C D
A B C D             <-- ALPHABET SQUARE
A B C D
'''

ROWS=int(input('ENTER NUMBER OF ROWS FOR (ALPHABET SQUARE):'))

for row in range(1,ROWS+1):
    for item in range(ROWS):
        alphabet=chr(65+item)
        print(alphabet,end=' ')
    print()