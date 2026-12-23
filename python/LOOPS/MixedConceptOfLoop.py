# for i in range(1, 11):
#     print(i, end=" ")

# print()                 # SAME AS STRING , LIST,TUPLE -> SLICING

# for i in range(1, 11, 2):
#     print(i, end=" ")

# # --------------------------------------------------------------------------------------------------------------

# for char in "   HELLO":
#     print(char)

# --------------------------------------------------------------------------------------
# **** READ FULL YOU CAN GET IT..

# THE `ENUMERATE()` FUNCTION ADDS A COUNTER (INDEX) TO AN ITERABLE AND RETURNS IT AS AN ENUMERATE OBJECT. THIS IS PARTICULARLY USEFUL WHEN YOU NEED BOTH THE INDEX AND THE VALUE OF THE ELEMENTS WHILE ITERATING THROUGH A COLLECTION.

fruits = ["apple", "banana", "cherry"]

enumerated_fruits = list(enumerate(fruits))
print(enumerated_fruits)
print("INITILIZE THE LIST WITH ENUMERATE..")
for index, fruit in enumerate(enumerated_fruits):
    print(f"index:{index} , Fruit:{fruit}")

print()

# BOTH HAVE DIFFERENT OUPUTS OF ENUMERATE

fruits = ["apple", "banana", "cherry"]
print(fruits)
print("INITILIZE THE LIST WITHOUT ENUMERATE..")
for index, fruit in enumerate(
    fruits, 1
):  # ->THE LOOP STARTS WITH INDEX 1 INSTEAD OF THE DEFAULT 0, AND EACH FRUIT IS PAIRED WITH THE INDEX STARTING FROM 1.
    print(f"index:{index} , Fruit:{fruit}")

# -------------------------------------------------------------------------------------------------------------

# ** ZIP..

# USING 'IN' WITH ZIP() ALLOWS YOU TO ITERATE OVER TWO OR MORE LISTS AT THE SAME TIME, PAIRING ELEMENTS FROM EACH LIST TOGETHER IN TUPLES.
names = ["Alice", "Bob", "Charlie"]
scores = [90, 85, 88]
for name, score in zip(names, scores):
    print(f"{name}: {score}")
    # Outputs:
    # Alice: 90
    # Bob: 85
    # Charlie: 88
