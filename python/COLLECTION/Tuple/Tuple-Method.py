# A **TUPLE** IS AN IMMUTABLE, ORDERED COLLECTION OF ELEMENTS IN PYTHON. IT CAN STORE MULTIPLE ITEMS DIFFERENT DATA TYPES, AND ELEMENTS ARE ENCLOSED IN PARENTHESES `()`.

# Immutable: Once created, you cannot modify a tuple.
# Ordered: Items are stored in the order they are added.
# Allows duplicates: You can have multiple occurrences of the same value.
# Methods: .count(), .index(), but you can't add or remove elements.

# NOTE: # TUPLE NOT HAVE ANY TRICK TO REMEMBER METHODs BECAUSE ITS IMMUTABLE U CANNOT CHANGE. 

# TUPLE ARE IMMUTABLE

A = 1  # THIS IS AN INTEGER,NOT A TUPLE.
print(type(A))
print(A)

# CORRECT WAY TO CREATE A SINGLE-ELEMENT TUPLE
TUPLE = (1,)
print(type(TUPLE))
print(TUPLE)

# TUPLE METHODS
tuplee = (1, 2, 3, 4, 5, 6, 7)
print(
    tuplee.count(7)
)  # count() METHOD IS USE TO COUNT HOW MANY TIMES SAME ELEMENT IS PRESENT.

tuplee1 = (8, 9, 10, 11)
print(tuplee + tuplee1)  # CONCATENATION OF TWO TUPLES

# REPEAT TUPLE ELEMENTS TWICE USING MULTIPLICATION (*)
tuplee2 = tuplee1 * 2
print(tuplee2)  # OUTPUT: TUPLE ELEMENTS REPEATED TWICE.

# CHECK IF 2 EXISTS IN tuplee1 (MEMBERSHIP CHECK)
print(2 in tuplee1)  # OUTPUT: FALSE (2 IS PRESENT IN tuplee1)
print(1 in tuplee)

# LENGTH() method
print(len(tuplee))

print(tuplee.index(1)) # MAKE SURE THE ELEMENT IS ALWAYS BE PRESENT WHILE USING index() method
                      # OTHER-WISE IT WILL PROVIDE ERROR IF THAT ELEMENT IS NOT PRESENT
                       
# TUPLE SLICING
TupleSlicing=(1,2,3,4,5,6)
TupleSlicing[0:4]