# OVERVIEW OF ENUMERATE()
# THE ENUMERATE() FUNCTION IN PYTHON IS A BUILT-IN FUNCTION THAT ADDS A COUNTER TO AN ITERABLE (LIKE LISTS, TUPLES, OR STRINGS) AND RETURNS IT AS AN ENUMERATE OBJECT. THIS ALLOWS YOU TO LOOP THROUGH THE ITERABLE WHILE KEEPING TRACK OF THE INDEX OF EACH ITEM.

# SYNTAX

# ENUMERATE(ITERABLE, START=0)
# ITERABLE: ANY SEQUENCE (LIKE A LIST OR TUPLE) THAT CAN BE ITERATED OVER.
# START: (OPTIONAL) THE STARTING INDEX FOR THE COUNTER. DEFAULT IS 0.

# KEY POINTS:
# RETURNS AN ITERATOR:

# THE ENUMERATE() FUNCTION RETURNS AN ENUMERATE OBJECT, WHICH IS AN ITERATOR THAT PRODUCES TUPLES CONTAINING AN INDEX AND THE CORRESPONDING VALUE FROM THE ITERABLE.

# ---------------------------------------------------------------------------------------------------------------------------------------------------------------

# BASIC LOGIC OF ENUMERATE IS IF YOU HAVE A COLLECTION ' fruits = ['apple', 'banana', 'cherry']' AND THAT COLLECTION YOU CONVERT INTO ENUMERATE ' enumerated_fruits = (enumerate(fruits)) ' SO,NOW, THIS CONVERTED ENUMERATE VARIABLE STORE THE OBJECT(WRAP GIFT) AND ONCE YOU ITERATE(OPEN GIFT) THEN YOU CANNOT ITERATE AGAIN..   BUT, IF CONVERT THAT IT INTO ANY COLLECTION MEANS STORE IN 'CAMPUS BOX' LIKE 'LIST' ' enumerated_fruits = list(enumerate(fruits)) ' <- ' CAMPUS BOX ' AND THEN YOU ITERATE IT INTO AND  OPEN AGIAN AND AGAIN TO SEE ELEMENT.


# EXAMPLE:
fruits = ['apple', 'banana', 'cherry']

enumerated_fruits = list(enumerate(fruits))
print(enumerated_fruits)

print()  # blank line for readability
print(enumerated_fruits)
for item in enumerated_fruits:
    print(item)
    

print()  # blank line for readability


# BY THIS OUTPUT YOU WILL NOT GET LIKE 
# [(0, 'mango')]
# [(1, 'banana')] <- ..THIS Why brackets are gone?
# Because you're printing each tuple, not the entire list.
# Tuples use () — so you see round brackets, not the square ones of a list. NOTE: ONLY IF YOU WANT TO PRINT ENTIRE DATA AT ONCE THEN ONLY THAT BRACKETS GETS COME..


for item in enumerated_fruits:
    print([item])

print()  # blank line for readability

# CONSUMPTION OF ENUMERATE OBJECT:

# ONCE YOU ITERATE OVER AN ENUMERATE OBJECT, IT GETS CONSUMED.
# YOU CANNOT ITERATE OVER IT AGAIN UNLESS YOU RECREATE IT.
# DETAIL EXPLANATION IS BELOW:

enumerated_fruits = enumerate(fruits) # SEALED PACK(enumerate) HAS OPEN AND NOW, OBJECT IS STORED IN VARIABLE.NOW, YOU CAN ONLY USE FOR ONCE.BECAUSE IT HAS NOT STORED IN ANY TYPE OF COLLECTION {TUPLE,LIST,DICTIONARY}.
for item in enumerated_fruits:
    print(item)  # PRINTS EACH TUPLE

print()  # blank line for readability

# TRYING TO ITERATE AGAIN WILL YIELD NO OUTPUT
for item in enumerated_fruits:
    print(item)  # NO OUTPUT

print()  # blank line for readability

# PRINTING ENUMERATE OBJECT:

# PRINTING AN ENUMERATE OBJECT DIRECTLY SHOWS A REFERENCE (MEMORY ADDRESS) RATHER THAN ITS CONTENTS.

# EXAMPLE:
# NOTE: DETAILED EXPLANATION OF WHY ENUMERATE OBJECT WORKS ONLY ONE TIME:

print(enumerate(fruits))  # ✅ Why does print(enumerate(fruits)) show <enumerate object at 0x...>?

# Because enumerate(fruits) creates an *enumerate object*, not a list.
# It's like a special sealed container that gives (index, value) pairs only when used.

# 📦 Analogy:
# Imagine enumerate(fruits) is like a sealed gift box filled with pens (data).
# - print(enumerate(fruits)) → you're just showing the sealed box(Outer Packing) to your friend.
#   Output: <enumerate object at 0x...> (shows the object, not its contents)
# - list(enumerate(fruits)) → you open the box and show what's inside.
#   Output: [(0, 'apple'), (1, 'banana'), (2, 'cherry')]

# 📝 Note:
# Enumerate objects can be iterated *only once*.
# - To see data once: use list(enumerate(fruits)) or a for loop.
# - To reuse: store it in a list or dictionary (like a pencil pouch or campus box).

print()  # blank line for readability

# USING WITH FOR LOOPS:

# YOU CAN EASILY LOOP THROUGH THE ITEMS IN AN ENUMERATE OBJECT USING A FOR LOOP.

# EXAMPLE:
for index, fruit in enumerate(fruits):
    print(f'Indexx: {index}, Fruit: {fruit}')

print()  # blank line for readability

# CUSTOM STARTING INDEX:

# YOU CAN SPECIFY A DIFFERENT STARTING INDEX FOR ENUMERATION.

# EXAMPLE:
for index, fruit in enumerate(fruits, start=1): # NOW, IF YOU THINK I'M PRINTING ENUMERATE OBJECT AFTER ABOVE FOR LOOP AND ITEMS ALSO PRINTING WHY? SO, THAT IS HAPPING BECAUSE THIS LOOP IS RECREATE THE ENUMERATE OBJECT OF 'fruits'
    print(f'Indexx: {index}, Fruit: {fruit}')

print()  # blank line for readability

# CONVERTING TO LIST OR TUPLE:

# YOU CAN CONVERT THE ENUMERATE OBJECT TO A LIST OR TUPLE IF YOU NEED TO ACCESS ITS CONTENTS MULTIPLE TIMES.

# EXAMPLE:
enumerated_list = list(enumerate(fruits))
print(enumerated_list)  # OUTPUT: [(0, 'apple'), (1, 'banana'), (2, 'cherry')]

print()  # blank line for readability

# ACCESSING NEXT ELEMENT:

# YOU CAN USE THE NEXT() FUNCTION TO ACCESS THE NEXT ELEMENT FROM AN ENUMERATED SEQUENCE.

# EXAMPLE:
enumerated_fruits = enumerate(fruits)
next_element = next(enumerated_fruits)
print(f'Next Element: {next_element}')  # OUTPUT: NEXT ELEMENT: (0, 'apple')

print()  # blank line for readability

# CONCLUSION

# THE ENUMERATE() FUNCTION IS A POWERFUL TOOL IN PYTHON THAT SIMPLIFIES LOOPS REQUIRING COUNTERS BY ELIMINATING THE NEED FOR MANUAL INDEX MANAGEMENT. IT ENHANCES CODE READABILITY AND EFFICIENCY WHEN WORKING WITH ITERABLES.

# ADDITIONAL EXAMPLE:

# HERE’S A COMPLETE EXAMPLE COMBINING SEVERAL POINTS DISCUSSED:
students = ['Alice', 'Bob', 'Charlie']

# USING ENUMERATE WITH DEFAULT STARTING INDEX
for index, student in enumerate(students):
    print(f'Student {index}: {student}')

print()  # blank line for readability

# USING ENUMERATE WITH CUSTOM STARTING INDEX
for index, student in enumerate(students, start=1):
    print(f'Student {index}: {student}')

print()  # blank line for readability

# CONVERTING TO LIST TO ACCESS MULTIPLE TIMES
enumerated_students = list(enumerate(students))
print(enumerated_students)  # OUTPUT WILL SHOW ALL STUDENTS WITH THEIR INDICES

print()  # blank line for readability

# ACCESSING NEXT ELEMENT USING NEXT()
student_iterator = enumerate(students)
print(next(student_iterator))  # OUTPUT WILL SHOW THE FIRST STUDENT WITH INDEX


# BASIC LOGIC OF ENUMERATE IS IF YOU HAVE A COLLECTION ' fruits = ['apple', 'banana', 'cherry']' AND THAT COLLECTION YOU CONVERT INTO ENUMERATE ' enumerated_fruits = (enumerate(fruits)) ' SO,NOW, THIS CONVERTED ENUMERATE VARIABLE STORE THE OBJECT(WRAP GIFT) AND ONCE YOU ITERATE(OPEN GIFT) THEN YOU CANNOT ITERATE AGAIN..   BUT, IF CONVERT THAT IT INTO ANY COLLECTION MEANS STORE IN 'CAMPUS BOX' LIKE 'LIST' ' enumerated_fruits = list(enumerate(fruits)) ' <- ' CAMPUS BOX ' AND THEN YOU ITERATE IT INTO AND  OPEN AGIAN AND AGAIN TO SEE ELEMENT.