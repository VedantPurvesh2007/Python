# List comprehension is a concise Python syntax for creating lists from iterables. It replaces traditional loops with a compact expression like [expression for item in iterable if condition]

# Experiment 1: for square of each element..

nums =[1,2,3,4,5]

nums_squared = []

# ------------------------------------------------
# Traditional way

for n in nums:
    square = n**2
    nums_squared.append(square)
    
print(nums_squared)
# ------------------------------------------------

# List Comprehension way

nums_squared = [n**2 for n in nums]
print(nums_squared)

# The list is built progressively during each iteration, but the assignment to the variable happens only once at the end when the entire list is complete.


# Here's what happens internally with `[n**2 for n in nums]`:
# ```
# Step 1: n = 1 → 1**2 = 1  → internal_list = [1]
# Step 2: n = 2 → 2**2 = 4  → internal_list = [1, 4]
# Step 3: n = 3 → 3**2 = 9  → internal_list = [1, 4, 9]
# Step 4: n = 4 → 4**2 = 16 → internal_list = [1, 4, 9, 16]
# Step 5: n = 5 → 5**2 = 25 → internal_list = [1, 4, 9, 16, 25]
# Step 6: Assignment happens → nums_squared = [1, 4, 9, 16, 25]