# TRICK TO REMEMBER -> "Anna Usually Does Interesting Dance In Sunny Cities."

# Anna: add()
# Usually: update() -> NOTE:THIS METHOD IS DESIGNED TO ADD ITERABLES LIKE...
'''my_set = {1, 2, 3}

# ✅ WORKS - These are iterables
my_set.update([4, 5])        # List
my_set.update((6, 7))        # Tuple  
my_set.update("ab")          # String
my_set.update({8, 9})        # Another set

# ❌ FAILS - These are NOT iterables
my_set.update(10)            # TypeError: 'int' object is not iterable
my_set.update(3.14)          # TypeError: 'float' object is not iterable'''

'''If you want to add a single non-iterable element, use add():
my_set.add(10)  # ✅ Works for single elements'''

# Does: discard(), difference(), difference_update()
# Interesting: intersection(), intersection_update()
# Dance: isdisjoint(), issubset(), issuperset()
# In: union()
# Sunny: symmetric_difference(), symmetric_difference_update()
# Cities: clear()


# IF U WANT TO CREATE EMPYT HERE IS SYNTAX {SET_NAME=set()} OTHER IF U DO THESE SET={} IT WILL TREAT AS A DICTIONARY..

SET1 = {1, 2, 3, 4}
SET2 = {2, 4, 6, 8}

SET1|=SET2
print(SET1) # NEW SHORTCUT TO GET ALL ELEMENT OF SET2 IN SET1 BY '|=' OPERATOR

# .add() -> WHICH ADD 1 ELEMENT AT A TIME
SET1.add(10)  # OUTPUT -> { 1,2,3,4,10}


# .discard() -> WHICH REMOVES ELEMENT IF PRESENT ,BUT, IF ELEMENT IS NOT PRESENT THEN IT WILL NOT GIVE ANY ERROR,
# NOTE: PROVIDE DIRECT ELEMENT IN ANY COLLECTIONS LIKE LIST.
SET1.discard(10)  # OUTPUT -> {1,2,3,4}

# .remove() -> NOTE: IT REMOVES ELEMENT IF PRESENT ,BUT IF NOT THEN PROVIDE ERROR.
SET2.remove(8)  # OUTPUT -> {2,4,6}

# NOTE: DIFFERENCE BETWEEN (.discard() & .removes()) -> IS DISCARD() METHOD NOT GIVE ERROR IF ELEMENT IS NOT
# PRESENT BUT, REMOVE() METHOD PROVIDE ERROR WHEN ELEMENT IS NOT PRESENT IN SPECIFIC SET.

# .difference() -> IT GIVE ELEMENT OF SET WHICH IS IN PARENTHESES.
# FOR EXAMPLE SET2.difference(SET8) -> IT WILL GIVE ELEMENT OF SET8 WHICH IS NOT SAME(COMMON) IN SET2.

print("SET1 -> ", SET1)
print("SET2 -> ", SET2)
SET2.difference(SET1)  # OUTPUT FROM ABOVE INFO WILL BE {1,3}

# difference_update() -> THIS METHOD WILL JUST STORE THE OUTPUT IN SET WHICH IS WRITTEN FIRST.

SET2.difference_update(
    SET1
)  # OUTPUT IS SAME AS ABOVE BUT, IT STORE IN SET2 BEACUSE IT WRITTEN FIRST IN THIS LINE.

# intersection() -> IT GIVE ONLY COMMON ELEMENTS BETWEEN TWO SETS
SET2.intersection(SET1)
SET2.intersection_update(SET1)  # AFTER FINDINIG COMMON ELEMENT IT WILL STROE IN SET2


SET2.update({1, 3, 5, 7})

print(SET2.isdisjoint(SET1))  # IT WILL CHECK THAT NOT ANY SAME ELEMENT IN BOTH SET.

print(
    SET1.issubset(SET2)
)  # IT WILL CHECK THAT SET2 HAS ALL ELEMENTS NOT ONLY ONE ELEMENT BUT ALL ELEMENT OF SET1 IN SET2.

print(
    SET1.issuperset(SET2)
)  # IT WILL SAME AS issubset() method BUT THE FLOW OF CHECKING ALL ELEMENTS NOT ONLY ONE
# ELEMENT IS SAME IN ANOTHER SET.

print("SET2", SET2)
print("SET1", SET1)
print(
    SET1.symmetric_difference(SET2)
)  # DIFFERENT ELEMENT FROM BOTH SETS WHICH IS NOT COMMON.
SET2.symmetric_difference_update(SET1)  # SAME AS VERY ABOVE JUST STORE IN SET2.

print("AFTER UPDATION", SET2)
