# name = input("what's your name?")*

# # Remove whitespace from left and right
# name = name.strip()*

# print(f'hello, {name}')*

# # Capitalize user's name
# name = name.capitalize() # This helps even user write in sloopily way..

# print(f'hello, {name}')*

# # Title based capitalization
# name= name.title() # This turns into books type like capitalize first letter of each word!

# print(f'hello, {name}')*

# NOTE: * IN ABOVE IS A SECTION OF CODE.

# ---------------------------------------------------------------------------------------------------

# WE CAN CONCATE TWO DIFFERNET FUNCTIONS INTO ONE SINGEL LINE..

# name = input("what's your name? \n")
# name = name.strip().title()  # SO, THE FLOW OF THIS IS..
# print(name)
# STRATS FROM RIGHT OF EQUAL SIGN SO, 1st {name.strip()} -> THIS WILL RETURN "CUTTED SPACE FROM LEFT AND RIGHT" AND THEN
# {.title()}<- -> THIS WILL RETURN TITLED BASED LIKE CAPITALIZE FIRST LETTER OF EACH WORD!
    
# NOTE: THE FLOW IS FROM RIGHT OF EQUAL (=) SIGN

# NOTE: THERE IS ONE STEP FURTHER TO DO THIS JOB IN ONE LINE

name = input("what's your name?\n").strip().title()
print(name)

name = name.split()
print(name)
print(type(name)) # <class 'list'> BECAUSE -> Assign to 1 variable → becomes list

name1 = input("what's your name?\n").strip().title()
first , middle , last = name1.split()
name1 = name1.split(" ") # ['Vedant', '', '', 'Rajan', '', '', 'Adivarekar']
# The blank spcae is based on how much more than extra spaces you are there between words
print(name1)
print(type(first)) # <class 'str'>  BECAUSE -> Unpack into multiple variables → each becomes string (or whatever type inside the list)
print(f'middle -> {middle} , last -> {last}')


