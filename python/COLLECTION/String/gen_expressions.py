# =============================================================================
# COMPLETE GENERATOR EXPRESSION GUIDE 🚀
# All Your Questions Answered with Examples!
# =============================================================================

# =============================================================================
# 1. WHAT IS A GENERATOR EXPRESSION?
# =============================================================================
# A shortcut to create lists/data without writing full loops
# Pattern: [WHAT_YOU_WANT for ITEM in SOURCE]
# Translation: "Give me WHAT_YOU_WANT for each ITEM in SOURCE"

print("=== BASIC CONCEPT ===")

# Long way (traditional loop):
squares_long = [1, 2, 3, 4]
for num in squares_long:
    squares_long.append(num * num)
print("Long way:", squares_long)

# Short way (generator expression):
squares_short = [num * num for num in [1, 2, 3, 4]]
print("Short way:", squares_short)

# =============================================================================
# 2. THE MYSTERIOUS VARIABLE ORDER QUESTION 🤔
# Your Question: "Why can we use 'num' before declaring it in 'for num in'?" OR WHY THIS PATTERN LIKE [WHAT_YOU_WANT for ITEM in SOURCE]
# =============================================================================

print("\n=== VARIABLE ORDER MYSTERY ===")

# What we write:
# [num * num for num in [1, 2, 3, 4]]
#  ↑ USE       ↑ DECLARE
# We USE 'num' before we DECLARE it!

# Python's SECRET reading order:
# Step 1: Python reads "for num in [1, 2, 3, 4]" FIRST (creates variable)
# Step 2: Python goes back to "num * num" (now variable exists!)

# This is why the red line disappears when you complete the 'for' part!

example = [x * 2 for x in [10, 20, 30]]
print("Double numbers:", example)
# Python process: 1) Create 'x' from [10,20,30], 2) Use 'x' in 'x * 2'

# =============================================================================
# 3. WHY NOT WRITE FOR LOOP FIRST? 🤷‍♂️
# Your Question: "Why not write 'for num in [1,2,3,4] [num*num]'?"
# =============================================================================

print("\n=== DESIGN PHILOSOPHY ===")

# Reason 1: READABILITY - What you want comes first
# [num * num for num in [1, 2, 3, 4]]
# Translation: "I want squared numbers from this list"
# Human brain: WHAT first, HOW second

# Reason 3: CONSISTENCY with other Python functions
# map(function, data) - function first, data second
# [expression for item in data] - expression first, data second

names = ["alice", "bob", "charlie"]
upper_names = [name.upper() for name in names]
print("Uppercase names:", upper_names)

# =============================================================================
# 4. HOW LOOP ITERATION WORKS IN GENERATOR EXPRESSIONS 🔄
# Your Question: "How does it process ALL pairs automatically?"
# =============================================================================

print("\n=== LOOP ITERATION PROCESS ===")

DICTIONARY_BOOK = {
    1: "DO IT TODAY",
    2: "POWER OF SUBCONCIOUS MIND",
    3: "GITA",
    4: "DON'T SHUT UP",
}

# Step-by-step process of: [f"{k}:{v}" for k, v in DICTIONARY_BOOK.items()] <- THIS MEANS THAT I WANT TO CONVERT [f "{k},{v}""] <- into string from for loop..

# So, the use of f-string in these below context is to convert each key value pair very shortly line of code {result = f"{k}:{v}"} else we need to write other long solution.

print("Step-by-step iteration:")
for k, v in DICTIONARY_BOOK.items():
    result = f"{k}:{v}" # And if doubt come that what if we not put 'f' before "{k}:{v}" then these section -> "{k}:{v}" treated as only a normal string not as like a differentiate part which f-string does where to differentiate variable part. 
    print(f"Step: k={k}, v='{v}' → Result: '{result}' , type:{type(result)}")

# The generator expression does ALL these steps automatically:
book_list = [f"{k}:{v}" for k, v in DICTIONARY_BOOK.items()]
print("Generator result:", book_list)

# IMPORTANT: Loop stays ACTIVE until all items are processed!
# - Each iteration overwrites k, v with new values
# - Loop doesn't exit after each conversion
# - Only exits when no more items left

# =============================================================================
# 5. F-STRING AUTOMATIC CONVERSION 📝
# Your Question: "How does f'{k}:{v}' convert integers to strings?"
# =============================================================================

print("\n=== F-STRING MAGIC ===") 

# f-strings automatically convert ANY type to string
k = 1  # integer
v = "DO IT TODAY"  # string
result = f"{k}:{v}"  # f-string converts 'k'{Because it's integer} to string automatically. NOTE: WHY I HAVE ENCLOSED TWO VARIABLES IN BRACES INDIVIDUALLY BECAUSE F-STRING NEEDS TO ENCLOSED VARIABLE IN BRACES..
print(f"k={k} (type: {type(k)})")
print(f"Result: '{result}' (type: {type(result)})")

# This is why your original .join() failed:
# DICTIONARY_BOOK keys are integers, .join() needs strings
# But f-string solves this by auto-converting!


# =============================================================================
# 6. PRACTICAL EXAMPLES - FROM SIMPLE TO ADVANCED 💪
# =============================================================================

print("\n=== PRACTICAL EXAMPLES ===")

# Example 1: With conditions (filtering)
all_numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_squares = [n * n for n in all_numbers if n % 2 == 0]
print("Even number squares:", even_squares)

# THIS IS BEST TWO EXAMPLEs..

# Example 2: Nested data
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened = [num for row in matrix for num in row]
print(
    "Flattened matrix:", flattened
)  # NOTE: I WANT TO LEARN THIS CONEPT HOW THIS TRAVERSING AND FETCHING IS HAPPENING..

# QUESTION: WHAT matrix variable carries in loop and, what first iteration get whole matrix or just first row..
# matrix is like a BOX containing 3 smaller boxes
# matrix = [
#     [1, 2, 3],  ← Box 1
#     [4, 5, 6],  ← Box 2
#     [7, 8, 9]   ← Box 3
# ]

# for row in matrix:
# Iteration 1: row gets Box 1 [1, 2, 3]
# Iteration 2: row gets Box 2 [4, 5, 6]
# Iteration 3: row gets Box 3 [7, 8, 9]

# NOTE : matrix always stays the WHOLE collection of boxes!

# =============================================================================
# 🎉 CONGRATULATIONS! 🎉
# You now understand generator expressions completely!
# From basic concepts to advanced patterns, you've got it all!
# =============================================================================

