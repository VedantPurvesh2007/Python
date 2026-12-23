import math

# For positive numbers
print(math.floor())  # Output: 3 (rounds down)
print(math.floor(3.2))  # Output: 3 (rounds down)
print(math.floor(3))

# For negative numbers
print(math.floor(-3.7))  # Output: -4 (rounds down)
print(math.floor(-3.2))  # Output: -4 (rounds down)

print(math.floor(3.5)) # Output: 3 (rounds down)
print(math.floor(-3.5)) # Output: -4 (rounds down)
print(math.floor(-3))                                                              


print(math.floor(7.5)) # Output; 7 (rounds down)


# MATH.FLOOR(): ->> IN ANY CASE IT WILL ROUNDS DOWN NOT ** UP**.

# ALWAYS ROUNDS DOWN TO THE NEAREST INTEGER, REGARDLESS OF WHETHER THE DECIMAL PART IS ABOVE OR BELOW 0.5.
# FOR POSITIVE NUMBERS, IT ROUNDS DOWN TO THE NEXT SMALLEST INTEGER.
# FOR NEGATIVE NUMBERS, IT ROUNDS DOWN FURTHER AWAY FROM ZERO (MORE NEGATIVE).

# NOTE: If we single '/' then answer always in float even for 6 / 2 = 3.0