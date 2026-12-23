# NOTE : SPLITLINE,SWAPCASE,TRANSLATE IS REMAINING


# TRICK "Lions Jump And Catch Fish With Stunning Skills To Defeat Irregular Cats"
# LIONS: lower, lstrip

# lower() -> CONVERT ALL IN LOWER-CASE

string = " VEDANT"
print(string.lower())  # OUTPUT: 'vedant'
# lstrip() -> REMOVES THE LEADING SPACE FROM STRING.

# lstrip() -> THE LSTRIP() METHOD IN PYTHON IS USED TO REMOVE ALL LEADING CHARACTERS (WHITESPACE BY DEFAULT) FROM THE BEGINNING OF A STRING. IT CAN TAKE AN OPTIONAL PARAMETER, CHARS, WHICH SPECIFIES A SET OF CHARACTERS TO BE REMOVED. IF NO ARGUMENT IS PROVIDED, IT REMOVES ALL LEADING WHITESPACE CHARACTERS.

# 1ST LEADING SPACE REMOVAL..
statement_string = " VEDANT KAUSHAL IS A GOOD BOY"
print(statement_string.lstrip())  # THIS REMOVES LEADING SPACES TOO..

# 2ND HAVING A PARTICULAR CHARACTER WITH SPACE REMOVAL..
statement_string = "**VEDANT KAUSHAL IS A GOOD BOY"
print(
    statement_string.lstrip(" *")
)  # THIS REMOVES LEADING SPACE AND '*' CHARACTER TOO.



# ----------------------------------------------------------------------------------------------------------------


# JUMP: join() -> THE `JOIN()` METHOD IN PYTHON IS A POWERFUL AND VERSATILE STRING METHOD USED TO CONCATENATE ELEMENTS OF AN ITERABLE (LIKE A LIST OR TUPLE) INTO A SINGLE STRING, WITH A SPECIFIED SEPARATOR BETWEEN EACH ELEMENT.

# NOTE: JOIN() WILL YOU CAN USE IN ANY ITERABLE OBJECT.

# BASIC USAGE OF JOIN() METHOD:
WORD = ["HELLO", "WORLD"]
SENTENCE = " ".join(WORD)
print(SENTENCE)  # OUTPUT: 'HELLO WORLD'

# USING DIFFERENT SEPARATOR:
ITEM = ["APPLE", "BANANA", "MANGO"]
RESULT = ",".join(ITEM)
print(RESULT)  # OUTPUT: 'APPLE,BANANA,MANGO'

# IN THIS WAY U CAN USE JOIN() METHOD IN ANY ITERABLE OBJECT.

# 'NOTE': HANDLING NON-STRING ELEMENT:
# If you attempt to join an iterable that contains non-string elements, Python will raise a TypeError.

MIXED = ["PYTHON", "IN", 1, "NUMBER"]
# MIXED_STRING=' '.join(MIXED) # THIS WILL RAISE A TYPE ERROR.

# IN DICTIONARY JOIN BY DEFAULT FOR KEYs BECAUSE THAT THE NATUARAL BEHAVIOR OF DICTIONARY WHILE PRINTING NORMALY IT PRINTS ONLY KEY IF YOU WON'T INSTRUCT BY SPECIFIC THING.. 
k = 1
v = 'DO IT TODAY'

result = f'{'k : v'} '
print(result)

# HOW IT WORKS.. 
# Step 1: Get first pair (1, 'DO IT TODAY')
#         → k=1, v='DO IT TODAY'
#         → Create f"{1}:{'DO IT TODAY'}" → "1:DO IT TODAY" 'NOTE': THIS IS THE WHOLE ITERATION OF 'JOIN' BRACKET WIITHOUT COMING OUTOF FOR LOOP..

# Step 2: Get second pair (2, 'POWER OF SUBCONCIOUS MIND')  
#         → k=2, v='POWER OF SUBCONCIOUS MIND'
#         → Create f"{2}:{'POWER OF SUBCONCIOUS MIND'}" → "2:POWER OF SUBCONCIOUS MIND"

# Step 3: Get third pair (3, 'GITA')
#         → k=3, v='GITA'
#         → Create f"{3}:{'GITA'}" → "3:GITA"

# Step 4: Get fourth pair (4, "DON'T SHUT UP")
#         → k=4, v="DON'T SHUT UP"
#         → Create f"{4}:{DON'T SHUT UP}" → "4:DON'T SHUT UP"

# 'NOTE' : IF YOU WANTED KNOW HOW LOOP FOR DICTIONARY IS WORKING THEN GO-REFER 'FILE' → String(folder_name)/gen_expressions.py(file_name)


# WHAT IF WE DO THIS MANUALLY LIKE THIS..
__ = {
    1:"DO IT TODAY",
    2:"POWER OF SUBCONCIOUS MIND",
    3:"GITA",
    4:"DON'T SHUT UP"
}
result = []
for k,v in __.items():
    result.append(f'{k}:{v}')
    
join = ','.join(result)
print(join)
# --------------------------------------------------------------------------------------------------------------
# AND: ISALPHA,ISALNUM

# THE ISALPHA() METHOD CHECKS IF ALL CHARACTERS IN A GIVEN STRING ARE ALPHABETIC (I.E., LETTERS FROM A TO Z, BOTH UPPERCASE AND LOWERCASE). IT RETURNS TRUE IF EVERY CHARACTER IN THE STRING IS AN ALPHABET LETTER AND FALSE IF THERE ARE ANY NON-ALPHABETIC CHARACTERS, SUCH AS NUMBERS, SPACES, OR SPECIAL CHARACTERS.


# Example 1: All ALPHABETIC CHARACTERS..
print("HELLOWORLD".isalpha())  # Output: True
print("HelloWorld".isalpha())  # Output: True

# Example 2: Contains numbers
print("Hello123".isalpha())  # Output: False

# Example 3: Contains spaces
print("Hello World".isalpha())  # Output: False

# Example 4: Mixed characters
print("Hello!@#".isalpha())  # Output: False


# ISALNUM() METHOD IN PYTHON CHECKS IF ALL CHARACTERS IN A STRING ARE ALPHANUMERIC
# (LETTERS AND NUMBERS). IT RETURNS TRUE IF EVERY CHARACTER IS ALPHANUMERIC AND FALSE
# IF THERE ARE ANY NON-ALPHANUMERIC CHARACTERS, SUCH AS SPACES OR SPECIAL SYMBOLS.

# SYNTAX
# string.isalnum()

# EXAMPLE USAGE
print("Python3".isalnum())  # OUTPUT: TRUE

print("Python 3".isalnum())  # OUTPUT: FALSE

print("Hello@World!".isalnum())  # OUTPUT: FALSE...

# -----------------------------------------------------------------------------------------------------------------

# CATCH: capitalize, count, center

# CAPATALIZE() :- IT CONVERTS THE FIRST CHARACTER OF STRING TO UPPERCASE.

TEXT = "python is fun"
print(TEXT.capitalize())  # OUTPUT: Python is fun

# -----------------------------------------------------------------------------------------------------------------

# COUNT() :- NUMBER OF OCCURRENCES OF PARTICULAR CHARACTER IN STRING.

print(TEXT.count("n"))  # OUTPUT: 2

# -----------------------------------------------------------------------------------------------------------------
# CENTER() :- THE CENTER() METHOD IN PYTHON IS USED TO CENTER-ALIGN A STRING WITHIN A SPECIFIED WIDTH BY ADDING PADDING ON BOTH SIDES.

# AND NUMBER IS WRITTEN IN THE CENTER() METHOD IS ON THE BASES OF TOTAL NUMBER OF CHARACTERS IN STRING AND SPACE
# OR CHARACTER YOU WANT TO ADD ON BOTH SIDES.

# NOTE: IF ANY CHARACTER HAS NOT PROVIDED THEN BY DEFAULT SPACE WILL BE ADDED.
print(TEXT.center(100, " "))

# -----------------------------------------------------------------------------------------------------------------

# FISH:- FIND(),FORMAT()
# FIND() :- USE TO FIND INDEX OF PARTICULAR CHARACTER OR SUBSTRING OF SENTENCE IN FULL SENTENCE OF STRING.

TEXT = "FIND THE SUBSTRING"
print(TEXT.find("SUBSTRING"))  # OUTPUT: (STARTING INDEX OF 'SUBSTRING 9 ')


# FORMAT()

NAME = "ALICE"
AGE = 25
MESSAGE = "HELLO, {}. YOU ARE {} YEARS OLD.".format(NAME, AGE)
print(MESSAGE)

FIRST_NAME = "ADA"
LAST_NAME = "LOVELACE"
MESSAGE = "HELLO,{1},{0}"  # HERE 0 IS FOR FIRST_NAME AND 1 IS FOR LAST_NAME.
print(MESSAGE.format(FIRST_NAME, LAST_NAME))

TXT = "FOR ONLY {price:.2f} DOLLARS!"
print(TXT.format(price=50))

# -----------------------------------------------------------------------------------------------------------------

# WITH: STARTSWITH() :startswith() :-THE startswith() METHOD IN PYTHON CHECKS IF A STRING BEGINS WITH A SPECIFIED PREFIX. IT RETURNS TRUE IF THE STRING STARTS WITH THAT PREFIX AND FALSE OTHERWISE.

STARTSWITH = "PYTHON IS GOOD LANGUAGE.."
print(STARTSWITH.startswith("PYTHON"))  # OUTPUT: TRUE

# STUNNING : strip, split, splitlines, swapcase

# strip() -> DIFFERENT WAY OF USING STRIP METHOD..

# 1ST LEADING SPACE REMOVAL..
statement_string = " VEDANT KAUSHAL IS A GOOD BOY"
print(statement_string.strip())  # This removes both leading and trailing spaces

# 2ND TRAILING SPACE REMOVAL..
statement_string = "VEDANT KAUSHAL IS A GOOD BOY "
print(statement_string.strip())  # This removes both leading and trailing spaces

# 3RD HAVING A PARTICULAR CHARACTER WITH SPACE REMOVAL..
statement_string = " **VEDANT KAUSHAL IS A GOOD BOY"
print(
    statement_string.strip(" *")
)  # THIS REMOVES BOTH LEADING SPACE AND '*' CHARACTER TOO.

# 4TH HAVING A PARTICULAR CHARACTER WITH SPACE AT END, REMOVAL..
statement_string = "VEDANT KAUSHAL IS A GOOD BOY* *"
print(statement_string.strip(" *"))  # This removes trailing '*' characters

# 5TH HAVING A PARTICULAR CHARACTER WITH SPACE AT START AND END, REMOVAL..
statement_string = " *VEDANT KAUSHAL IS A GOOD BOY* "
print(
    statement_string.strip("* ")
)  # This removes both leading and trailing spaces and '*' characters too.

# OR
statement_string = " *VEDANT KAUSHAL IS A GOOD BOY* "
print(
    statement_string.strip(" *")
)  # NOTE: THE POSITION OF '*' AND ' ' DOESN'T MATTER IN STRIP METHOD WHILE
# REMOVING THE LEADING AND TRAILING SPACES WITH PARTICULAR CHARACTER.


# SPLIT():- THE SPLIT() METHOD IN PYTHON SPLITS A STRING INTO A LIST OF SUBSTRINGS AND RETURNS THE LIST.

LIST = "PYTHON IS FUN"
print(LIST.split())  # OUTPUT: ['PYTHON', 'IS', 'FUN']

# --------------------------------------------------------------------------------------------------------------

# TO: TITLE,TRANSLATE IS REMAINING


# TITLE() :- THE TITLE() METHOD IN PYTHON CONVERTS THE FIRST CHARACTER OF EACH WORD IN A STRING TO UPPERCASE (AND THE REST TO LOWERCASE).
text = "python is fun"
print(text.title())  # "Python Is Fun" (capitalizes each first word of the sentence)

#  --------------------------------------------------------------------------------------------------------------

# DEFEAT: isdigit()
num = "12345"
print(num.isdigit())  # TRUE (ALL DIGITS)

# --------------------------------------------------------------------------------------------------------------

# Irregular: isidentifier, islower, isupper


# ISLOWER() :- THE ISLOWER() METHOD IN PYTHON CHECKS IF ALL CHARACTERS IN A GIVEN STRING ARE LOWERCASE.

print(LIST.islower())  # OUTPUT: FALSE

# ISSUPPER() :- THE ISSUPPER() METHOD IN PYTHON CHECKS IF ALL CHARACTERS IN A GIVEN STRING ARE UPPERCASE.

print(LIST.isupper())  # OUTPUT: FALSE

# ISIDENTIFIER() :- IT CHECKS THAT THE TAKEN VARIABLE(IDENTIFIER) IS VALID OR NOT..

print(LIST.isidentifier())

# --------------------------------------------------------------------------------------------------------------

# CATS: casefold, index

# CASEFOLD:- THE CASEFOLD() METHOD IN PYTHON IS USED TO CONVERT A STRING INTO LOWERCASE.

LIST = "PYTHON IS FUN"
print(LIST.casefold())  # OUTPUT: python is fun


# IDEX() :-

print(LIST.index("IS"))  # OUTPUT: 7
