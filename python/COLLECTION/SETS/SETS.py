# SETS
# UNORDERED: The elements do not have a specific order, not access from index.
# UNIQUE VALUES: No duplicate elements are allowed.
# MUTABLE: You can add or remove elements.
# METHODS: .add(), .remove(), .union(), .intersection(), .difference(), etc.


# THE `UPDATE()` METHOD EXISTS IN SETS BECAUSE SETS, UNLIKE LISTS, ARE UNORDERED COLLECTIONS THAT ALLOW UNIQUE ELEMENTS, AND THEIR NATURE OFTEN INVOLVES MERGING OR ADDING MULTIPLE ELEMENTS. THE `UPDATE()` METHOD IN SETS IS USED TO ADD ELEMENTS FROM ANOTHER ITERABLE (E.G., LIST, TUPLE, SET) TO THE SET.

sets={1,2,3,4}
print(type(sets))

# add() -> ADDS A SINGLE ELEMENT TO THE SET. IF THE ELEMENT ALREADY EXISTS, IT DOES NOTHING (NO DUPLICATES).

sets.add(5)
print("ADD 5 NUMBER AT LAST",sets)
# .remove() -> REMOVES AN ELEMENT FROM THE SET. IF THE ELEMENT DOESN'T EXIST, IT RAISES A KEYERROR.

# NOT NEED TO GIVE INDEX DIRECT GIVE ELEMENT
sets.remove(4)
print(sets)

# .discard() -> REMOVES AN ELEMENT IF IT EXISTS. IF THE ELEMENT DOESN'T EXIST, IT DOES NOTHING (NO ERROR).
# GIVE ELEMENT NOT INDEX
sets.discard(5)
print("DISCARD THE 5 ELEMENT FROM THE SETS ->",sets)

# .pop() ->  REMOVES AND RETURNS A RANDOM ELEMENT FROM THE SET. IF THE SET IS EMPTY, IT RAISES A KEYERROR.
removed_element=sets.pop()
print(f"THE ELEMENT WHICH IS REMOVED IS {removed_element}")

# union() -> RETURNS A NEW SET CONTAINING ALL ELEMENTS FROM BOTH SETS (UNION OF SETS).
set1={1,2,3,4}
set2={4,6,7,8}
result=set1.union(set2)

# set3=set1+set2 ------>  # OPERATOR NOT SUPPORTED IN SETS
# print(result)
# print(set3)

# intersection() ->  RETURNS A NEW SET CONTAINING ONLY THE ELEMENTS COMMON TO BOTH SETS (INTERSECTION).
InterSection=set1.intersection(set2)
print(InterSection)

print(sets)

# update
sets.update({4,5})

sets.update({11}) # IT JUST PUSH ELEMENT AT LAST LIKE add().
print("AFTER UPDATION",sets)