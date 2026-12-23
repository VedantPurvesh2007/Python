# # DICTIONARY
# # MOST PROBABLE ordered: Items are stored as key-value pairs, and the order of insertion is not guaranteed (before Python 3.7) but, 
# # now most probably its ordered.
# # Keys are unique: Each key must be unique, but values can be duplicated.
# # Mutable: You can add, update, or remove key-value pairs.
# # Methods: .get(), .keys(), .values(), .items(), .update(), etc.

# # WHILE USING (in) <- KEYWORD IN DICTIONARY IT ONLY OPERATES ON KEYS NOT IN VALUES OF KEY.
# Marks = {
#     "Rohan": 80,
#     "Virdi": 90,
#     "Gauri": 77,
#     "Harsh": 70,
#     "Rudra": 90,
#     "Purvesha": 92,
#     "Vedant": 88,
# }
# print(Marks)

# # KEY DIFFERENCES REFERENCE VS. COPY:

# # 1.INITIALIZE THE ORIGNAL DICTIONARY TO NEW OR A SHALLOW DICTIONARY
# print("\n")
# print("INITIALIZE THE ORIGNAL DICTIONARY TO NEW OR A SHALLOW DICTIONARY.")
# Shallow_copy1 = Marks
# print(Shallow_copy1)
# Marks.update(
#     {"Gighisha": 98}
# )  # WHEN YOU ASSIGN ONE DICTIONARY TO ANOTHER (E.G., SHALLOW_COPY = MARKS), BOTH VARIABLES POINT TO THE SAME OBJECT IN MEMORY.SO, CHANGES MADE TO ONE WILL AFFECT THE OTHER.
# print(Marks)
# print(Shallow_copy1)


# # 2. COPYING THE ORIGNAL DICTIONARY TO NEW OR A SHALLOW DICTIONARYT
# print("\n")
# Shallow_copy2 = Marks.copy()
# print("COPYING THE ORIGNAL DICTIONARY TO NEW OR A SHALLOW DICTIONARY.")
# print(Shallow_copy2)
# Marks.update(
#     {"Gighisha": 98}
# )  #  USING THE COPY() METHOD CREATES A NEW DICTIONARY THAT IS A COPY OF THE ORIGINAL. CHANGES TO THE NEW DICTIONARY DO NOT AFFECT THE ORIGINAL.
# print(Marks)
# print(Shallow_copy2)

# print("\n")
# # 3. get()
# # RETRIEVES THE VALUE FOR THE KEY 'Purvesha'; RETURNS NONE IF THE KEY DOES NOT EXIST
# print("PURVESHA:", Marks.get("Purvesha"))

# # RETRIEVES THE VALUE FOR THE KEY 'RUHII'; RETURNS 'NOT FOUND' IF THE KEY DOES NOT EXIST
# print("RUHII:", Marks.get("RUHII", "NOT FOUND"))

# print("\n")
# # 4.items()
# print(
#     Shallow_copy1.items()
# )  # PURPOSE: THIS LINE CALLS THE ITEMS() METHOD ON THE DICTIONARY SHALLOW_COPY1.
# # OUTPUT:IT RETURNS A VIEW OBJECT THAT DISPLAYS A LIST OF KEY-VALUE PAIRS IN THE FORM OF TUPLES. FOR EXAMPLE, IF SHALLOW_COPY1 IS {'A': 1, 'B': 2}, THE OUTPUT WOULD BE:
# # DICT_ITEMS([('A', 1), ('B', 2)])

# print(
#     Shallow_copy1
# )  # PURPOSE: THIS LINE DIRECTLY PRINTS THE DICTIONARY `SHALLOW_COPY1`.
# # OUTPUT: IT DISPLAYS THE ENTIRE DICTIONARY AS IT IS, INCLUDING ALL KEY-VALUE PAIRS.

# print("\n")
# # 5. keys()
# print(Shallow_copy1.keys())  # RETURNS A VIEW OBJECT OF THE DICTIONARY’S KEYS.WITHOUT ITS VALUES..


# print("\n")
# # 6.values()
# print(Shallow_copy2.values())

# print("\n")
# # 7. pop() # WE CAN SELECT SPECIFIC KEY TO POP.
# print(
#     Shallow_copy2.pop("Gauri", "NOT FOUND")
# )  # REMOVES THE SPECIFIED KEY AND RETURNS ITS VALUE. IF THE KEY DOESN’T EXIST, RETURNS THE DEFAULT VALUE (IF GIVEN).
# print(Shallow_copy2.pop("SONIYA", "NOT FOUND"))  # SAME AS 3rd METHOD

# print("\n")
# # 8. popitem() IT CAN POP, INSERTED KEY WHICH IS AT LAST.
# print(Shallow_copy1.popitem())  # REMOVES AND RETURNS THE LAST INSERTED KEY-VALUE PAIR.

# print("\n")
# # 9. update()
# Shallow_copy1.update({"Purvesha": 35, "Soniya": 98})
# print(Shallow_copy1)

# # 10. setdefault() 

# # KEY EXIST 
# print(Marks.setdefault('VIRDI',90))  # OUTPUT: 88 (NO CHANGE, KEY EXISTS)

# # KEY NOT EXIST
# print(Marks.setdefault('Kaushal',100))  # OUTPUT: 95 (NEW KEY-VALUE PAIR ADDED)

# print(Marks.setdefault('Vedant',92),Marks.setdefault('Radha',-1)) # THIS ALSO, WORKS WELL
# print(Marks)

# # WHILE USING (in) <- KEYWORD IN DICTIONARY IT ONLY OPERATES ON KEYS NOT IN VALUES OF KEY.

# print(-1 in Marks) # NOTE: THIS IS VALUE IN KEYS OF Radha BUT, OUTPUT WILL BE FALSE BECAUSE 'in' KEYWORD IN DICTIONARY ONLY WORKS FOR KEYS LIKE AS BELOW..

# print( 'Radha' in Marks)

nums = {3: 5, 2: 8}
nums[2]
