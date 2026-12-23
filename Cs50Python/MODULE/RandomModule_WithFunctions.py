# Function:1

# Random module to use to want some randomness.
# where we have multiple function like if i want to play with coin so i need to choose exactly one element so, for that we have .choice() function.{which helps you to choose one element randomly from 'n' no. of elements..}

# The Purpose to use: To pick exactly one item from a list where every item has an equal chance of being picked.

# syntax accoding pythons documentation {random.choice(seq)} NOTE: (seq) Sequence means
# is a collection where the items are kept in a specific, ordered order, and you can access them using an integer index (like 0, 1, 2).

import random

coin = random.choice(["Heads", "Tails"])
# Uncomment
# print(coin)
# NOTE: list and tuple is why only allowed why not others -> because sequence(seq) is ordered and other collection such as sets and dictionary is not accessible with index and they are not ordered..


# Function:2
# randint() syntax according to pythons documentation : random.randint(a,b) where in argument we need to give number from which we want a random number among them not 'between'..

number = random.randint(1, 6)  # This will return single number among 1 to 20
# Uncomment
print(number)


# Function:3
# shuffle() syntax according to pythons documentation : random.shuffle(x) , Just keep in mind that this function not return any value in final.It just shuffle the given list or tuple because this both are only itself without returning any value..

# This below code is for shuffle and return the value but, it not , but then it give 'none' So, here question arrise that if nothing is returning then why 'cards'
# not defined error' not came because 'cards' is not assign any value from .shuffle() function as per it happen in {Exception folder (Experiment_4) file} where 'not defined error' is expalained

# Uncomment this below part to experiment.. (Experiment 1 shuffle)
cards = random.shuffle(["queen", "jack", "king"])

# Uncomment
# print(cards)

# and answer is(above question):You don't get a "Not Defined" error because the assignment completes successfully. Here is the breakdown:

# Right side runs first: Python executes random.shuffle().

# Default Return: Since shuffle() is designed to work "in-place," it doesn't have a return statement. In Python, any function that doesn't explicitly return a value automatically returns None.

# The Assignment: Python takes that None and assigns it to the variable cards.

# Since the variable cards was successfully created and filled with None, it is officially defined in memory. When you print it, you see the value it holds: None.


# Actual way to do this is..(Experiment 2 shuffle)
cards = ["queen", "jack", "king"]

random.shuffle(cards)
print(cards)


# In random module or any module have multiple functions so, in that we need to follow approach to read the functions that is took these information as below..

#How to "Read" a Function (The Pro Approach)
# When you look at a function in the Python docs, try to answer these three questions based on the syntax:
# 1.Arguments: What does it need? (A list? A single number? Optional settings?)
# 2.Return Type: What does it give back? (A float? An integer? None(by default)?)
# 3.Side Effects: Does it change the original data (like random.shuffle) or leave it alone?

# To get more information about module functions then go to {BasicInfoModule.txt} file in Moudle folder of CS50 folder..

