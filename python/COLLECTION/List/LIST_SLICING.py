# QUESTIONS
# 1. Basic Slicing:

nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# extract the following:
# First 5 elements.
# Last 3 elements.
# Every second element.
# Every third element, starting from the second element

print("QUESTION NUMBER 1 AND THEIR SUB-QUESTION")
# 1Q. First 5 elements.
print(nums[:5])

# 2Q.Last 3 elements.
print(nums[-3:])

# 3Q.Every second element.
print(nums[::2])

# 4Q.Every third element, starting from the second element
print(nums[1::3])

print(
    "----------------------------------------------------------------------------------------------------------"
)
# --------------------------------------------------------------------------------------------------------------------

# 2.Reverse Slicing:

# Reverse the list chars = ['a', 'b', 'c', 'd', 'e', 'f'] using slicing.
# Extract every second element from the list in reverse order.

chars = ["a", "b", "c", "d", "e", "f"]
print(chars[-1::-1])

# NOTE : QUESTION MIGHT COME IN YOUR MIND THAT WHY ABOVE IS NOT USE COMMONLY WHILE SLICING REVERSELY? ANSWER BELOW..

# BOTH GIVE SAME RESULT, BUT:
# NOTE: WHY THIS IS [::-1] (More Common)
# NOTE: READ BELOW REASON CAREFULLY ANSWER OF ABOVE QUESTION IS BELOW ONLY..

# Start: Default (last element when step is negative)
# Stop: Default (before first element when step is negative)
# Step: -1

'''WHY [::-1] IS PREFERRED:

Shorter and cleaner
More readable - clearly shows "just reverse everything"'''


chars = ["a", "b", "c", "d", "e", "f"]

print("QUESTION NUMBER 2 AND THEIR SUB-QUESTION")
# 1Q.reverse the list chars.
print(chars[::-1])

# 2Q.Extract every second element from the list in reverse order.
print(chars[::-2]) # IF YOU GET ANY DOUBT ABOUT -2 MEANS IT'S START FROM SECOND LAST ELEMENT THEN NOTE: IT WILL BY DEFAULT START WITH FROM LAST BECAUSE IF YOU PUT NEGATIVE (-) SIGN IN 'STEP' SECTION OF SLICING THEN IT WILL START FROM 'VERY LAST' ELEMENT ONLY. ''THAT IS THE MAIN PRINCIPLE OF SLICING NEGATIVELY''. BUT, YOU WANT TO START FROM ANY OTHER POSITION FROM LAST THEN { YOU HAVE TO PUT THAT INDEX VALUE AS PER POSITIVE THAT WILL GO FROM (0 - n) OR YOU HAVE TO PUT INDEX AS PER NEGATIVE VALUE WHICH IS START FROM (n - 0) } 

print(
    "----------------------------------------------------------------------------------------------------------"
)

# --------------------------------------------------------------------------------------------------------------------

# 3. Extracting Subsets:

# Given colors = ['red', 'green', 'blue', 'yellow', 'purple', 'orange'], create a new list with:
# The middle three colors.
# All colors except the first and last.

print("QUESTION NUMBER 3 THEIR SUB-QUESTION")

colors = ["red", "green", "blue", "yellow", "purple", "orange"]

# 1Q.The middle three colors.
print(colors[2:5])

# 2Q. All colors except the first and last.
print(colors[1:-1])

print(
    "----------------------------------------------------------------------------------------------------------"
)
# --------------------------------------------------------------------------------------------------------------------
print("QUESTION NUMBER 4 THEIR SUB-QUESTION")
# 4.Copying a List with Slicing:

# Copy the list numbers = [10, 20, 30, 40, 50] using slicing and verify if the new list is independent of the original by modifying an element in one and checking if it affects the other.

numbers = [10, 20, 30, 40, 50]

copied_numbers = numbers[:] # IN SIMPLE WORDS [:] MEANING OF <- THIS TAKING ALL ELEMENT FROM 1st - last FROM TO { copied_numbers } <- VARIABLES.MEANING OF IT IS JUST SHORTCUT TO TRAVERSE ELEMENT THROUGH SLICING WITH ANY SPECIFYING ENTRIES.NOTE: lIKE FROM NORMAL TRANSTITION OF COPYING FROM  VARIABLE TO ANOTHER VARIABLE AND THAT ANOTHER VARIABLE IF IT CHANGED THE IN COLLECTION SO, IT WILL IMPACT ON THE ORIGNAL VARIABLE.THIS THING IS NOT IN THIS SHORTCUT NOTE: IF YOU WANT TO CHECK BELOW IT HAS EXPERIMENTED ALSO..
numbers[1] = 100

print(numbers)
print(copied_numbers)

print(
    "----------------------------------------------------------------------------------------------------------"
)

# --------------------------------------------------------------------------------------------------------------------

print("QUESTION NUMBER 5 THEIR SUB-QUESTION")


# 5. Challenge Slicing:

# Given data = [1,
# 2, 3, [4, 5, 6], 7, 8], slice out the sublist [4, 5, 6] using slicing.

data = [1, 2, 3, 4, [5, 6], 7, 8]
print(data)
sublist = data[4]  # PASS 4 BECAUSE SUBLIST IS START FROM 4 AND IT AUTOMATICALLY INDICATE THE LAST INDEX OF SUBLIST
print(sublist)

print(
    "----------------------------------------------------------------------------------------------------------"
)

# --------------------------------------------------------------------------------------------------------------------

print("QUESTION NUMBER 6 THEIR SUB-QUESTION")

# 6. Skipping Elements:

# Given sequence = list(range(1, 21)), extract a list of numbers that are:
# Odd.
# Even.
# Multiples of 3.

# The range(1, 21) function generates a sequence of numbers starting from 1 up to (but not including) 21.

sequence = list(range(1, 21))
print(sequence)
print()

# odd
print("ODD NUMBERS FROM THE GIVEN SEQUENCE", sequence[::2])
print()
# Even
print("EVEN NUMBERS FROM THE GIVEN SEQUENCE", sequence[1::2])
print()
# Multiples of 3.
print("Multiples of 3. FROM THE GIVEN SEQUENCE", sequence[2::3])

print(
    "----------------------------------------------------------------------------------------------------------"
)

# --------------------------------------------------------------------------------------------------------------------

print("QUESTION NUMBER 7 THEIR SUB-QUESTION")
# 7. Using Negative Indexes:

# With fruits = ['apple', 'banana', 'cherry', 'date', 'fig', 'grape', 'kiwi'], use negative indexes to:
# Get the last 3 elements.
# Extract everything except the last 2 elements.
# Extract every second element from the end of the list towards the beginning.


fruits = ["apple", "banana", "cherry", "date", "fig", "grape", "kiwi"]
print(fruits)
print()
# 1Q. Get the last 3 elements.
print(fruits[-3:])
print()
# 2Q.Extract everything except the last 2 elements.

print(fruits[-2:])
print()
# 3Q.extract every second element from the end of the list towards the beginning.

print(fruits[-1::-2])

print(
    "----------------------------------------------------------------------------------------------------------"
)

# --------------------------------------------------------------------------------------------------------------------

# 8. Advanced Slicing Patterns:

# Given alphabet = list("abcdefghijklmnopqrstuvwxyz"), extract:
alpha=list('abcdefghijklmnopqrstuvwxyz')
# The first 10 letters in reverse order.
print(alpha[-17::-1])
# Every third letter, starting from 'c'.
print(alpha[2::3])
# The middle 10 letters in reverse order.

alpha=list('abcdefghijklmnopqrstuvwxyz')

print(len(alpha))
middle_ten = len(alpha)//2

in_reverse_order = alpha[middle_ten-5:middle_ten+5]
length = len(in_reverse_order)
print(in_reverse_order[length::-1])