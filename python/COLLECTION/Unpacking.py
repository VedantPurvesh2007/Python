# ==================================================
# Reason for Unpacking:
# Unpacking is the process of DISTRIBUTING ELEMENTS of an iterable (like a list or tuple)
# into MULTIPLE VARIABLES or using them as INDIVIDUAL ITEMS.# ==================================================
# Problem 1: Basic Unpacking into Variables


# ==================================================

def func(a,b):
    return a,b

# Function unpacking
set = {4,6}

S=func(*set) # *set -> THIS STATEMENT JUST UNPACKS 4,6 TEMPORARY IN MEMORY UNLESS U NOT STORED EXPLICITLY IN ANY VARIABLE..
print(S)
# ==================================================
MY_LIST = [10, 20, 30, 40, 50]

# Unpacking into individual variables
a, b, c, d, e = MY_LIST
print("Unpacked variables:", a, b, c, d, e)  # Output: 10 20 30 40 50

# Explanation:
# - The list MY_LIST is unpacked into 5 variables: a, b, c, d, e.
# - Each variable gets one element from the list.

# ==================================================
# Problem 2: Unpacking with * to Capture Remaining Elements
# ==================================================
MY_LIST = [10, 20, 30, 40, 50]

# Unpacking with * to capture remaining elements
a, *b, c = MY_LIST
print("First element (a):", a)  # Output: 10
print("Middle elements (*b):", b)  # Output: [20, 30, 40]
print("Last element (c):", c)  # Output: 50

# Explanation:
# - `a` gets the first element.
# - `*b` captures all middle elements as a list.
# - `c` gets the last element.

# ==================================================
# Problem 3: Unpacking into a List
# ==================================================
MY_LIST = [10, 20, 30, 40, 50]

# Unpacking into a new list
F = [*MY_LIST[:2]] # WE NEED BECAUSE 'F' VARIABLE SHOULD ITS A LIST.
print("Unpacked into a list (F):", F)  # Output: [10, 20]

# Explanation:
# - `[*MY_LIST]` unpacks the elements of MY_LIST and creates a new list.

# ==================================================
# Problem 4: Unpacking into a Tuple (Comma is Important!)
# ==================================================
MY_LIST = [10, 20, 30, 40, 50]

# Unpacking into a tuple (comma is required)
F = (*MY_LIST,) # COMMA IS IMPORTANT TO PUT FOR TO KNOW 'F' THAT ITS NOT A COLLECTION OF EXPRESSION ITS A TUPLE

print("Unpacked into a tuple (F):", F)  # Output: (10, 20, 30, 40, 50)

# Explanation:
# - `(*MY_LIST,)` unpacks the elements of MY_LIST and creates a tuple.
# - The comma is required to distinguish it from a grouping of expressions.

# ==================================================
# Problem 5: Unpacking into a Tuple Without Comma (Error)
# ==================================================
MY_LIST =( 10, 20, 30, 40, 50)

# This will throw a SyntaxError because the comma is missing
# F = (*MY_LIST)  # Uncommenting this line will cause an error

# Explanation:
# - Without the comma, `(*MY_LIST)` is treated as a grouping of expressions, not a tuple.
# - Python doesn't know what to do with the unpacked elements.

# ==================================================
# Problem 6: Unpacking in Function Calls
# ==================================================
def my_function(a, b, c):
    print("Function arguments:", a, b, c)

MY_LIST = [10, 20, 30]

# Unpacking into function arguments
my_function(*MY_LIST)  # Output: Function arguments: 10 20 30

# Explanation:
# - `*MY_LIST` unpacks the list into individual arguments for the function.

# ==================================================
# Problem 7: Merging Lists Using Unpacking
# ==================================================
LIST_1 = [1, 2, 3]
LIST_2 = [4, 5, 6]

# Merging two lists using unpacking
MERGED_LIST = [*LIST_1, *LIST_2]
print("Merged list:", MERGED_LIST)  # Output: [1, 2, 3, 4, 5, 6]

# Explanation:
# - `[*LIST_1, *LIST_2]` unpacks both lists and merges them into a new list.

# ==================================================
# Problem 8: Unpacking Nested Iterables
# ==================================================
NESTED_LIST = [1, [2, 3], 4]

# Unpacking nested iterables
a, [b, c], d = NESTED_LIST
print("Unpacked nested elements:", a, b, c, d)  # Output: 1 2 3 4

# Explanation:
# - The nested list `[2, 3]` is unpacked into `b` and `c`.

# ==================================================
# Problem 9: Unpacking with * in the Middle
# ==================================================
MY_LIST = [10, 20, 30, 40, 50]

# Unpacking with * in the middle
a, b, *c, d = MY_LIST
print("First two elements (a, b):", a, b)  # Output: 10 20
print("Middle elements (*c):", c)  # Output: [30, 40]
print("Last element (d):", d)  # Output: 50

# Explanation:
# - `a` and `b` get the first two elements.
# - `*c` captures the middle elements as a list.
# - `d` gets the last element.

# ==================================================
# Problem 10: Unpacking into a Single Variable (Invalid)
# ==================================================
MY_LIST = [10, 20, 30, 40, 50]

# This will throw a SyntaxError because * cannot be used with a single variable
# F = *MY_LIST  # Uncommenting this line will cause an error

# Explanation:
# - The `*` operator is meant to distribute elements, not assign them to a single variable.
# - Python doesn't know what to do with the unpacked elements in this context.

# ==================================================
# Problem 11: Fixing Unpacking into a Single Variable
# ==================================================
MY_LIST = [10, 20, 30, 40, 50]

# Correct way to unpack into a single variable (use a list or tuple)
F = [*MY_LIST]  # Creates a new list with []
print("Unpacked into a list (F):", F)  # Output: [10, 20, 30, 40, 50]

F = (*MY_LIST,)  # Creates a new tuple ()
print("Unpacked into a tuple (F):", F)  # Output: (10, 20, 30, 40, 50)

# NOTE:Explanation:
# - Use `[*MY_LIST]` to create a list or `(*MY_LIST,)` to create a tuple.