# STRING IS -> (IMMUTABLE) YOU CAN NOT MODIFY THE WRITTEN STRING.
h = "vedant"
# h='vedant'         # -> THE WAYS TO WRITE A STRING
# h='''vedant'''  # ->   # AND IMPORTANT WE CANNOT CHANGE THE ONE CHARACTER OF STRING,SUPPOSE IN "VEDANT" I WANT 'I' INSTEAD OF 'T' SO I CAN'T

# TO FIND LENGTH OF STRING
g = len(h)
print(g)


# IF I WANT SOME SPECIFIC PART OF STRING LIKE
# FROM ABOVE EXAMPLE I WANT "VED" -> PART IN MY SECOND STRING SO HERE IS WAY....

# SYNTAX
# variable_name = existing_variable_name[starting_from_where_you_want_that_string_-> put index_number : til_where_you_want_that_index_number]

G = h[0:3]
print(G)

# THIS IS THE METHOD() WHERE PRINT REVERSLY

# g=h[-1:-4] // THIS WILL NOT WORK BECAUSE WE HAVE TO GIVE FROM HOW MANY NUMBERS BACKWARD YOU TRAVEL LIKE
# '1' BACKWARD YOU WANT TO TRAVEL OR '2' OR SO ON..

# print(h[-1:-4:-1]) # -> VEDANT -

# [-1:-4:-1] <- Start at (-1): This is the last character 't'.
# End before (-4): This means stop just before the character at index -4 'd'.
# Step (-1): Move one step backward each time.


# TRICK EXPERIMENT QUIZZ (VEDANT) <- BY USING THIS STRING
# print(h[:5]) # -> IS THE SAME PRINT AS print(h[0:5])-
# print(h[0:]) # -> IS THE SAME PRINT AS print(h[0:6]) <- 6 MEANS LAST -1-
# LIKE IN (VEDANT) HAVE 6 CHARACTER SO, -1 ONE WILL BE '5' SO, LAST CHARATER ALSO INCULDE 'T'


print(
    h[:-6:-1]
)  # THIS -> OUT IS "EDANT" BECAUSE [:-6 :-1] -> CORRESPONDING TO [-1:-6:-1]-
print(h[-6::-1])  # HERE, END IS OMITTED SO, DEFAULT IS START OF STRING-
print(
    h[0 : len(h)]
)  # HERE, '0' IS STARTING INDEX AND 'len()' WILL RETURN WHOLE LENGTH OF THE STRING THAT IS '6'
# SO, SLICING METHOD IS EQUIVALENT TO print(h[0:5])

print(h[3:6])
