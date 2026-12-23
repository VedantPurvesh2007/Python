# NOTE: ITEGER DIVISION AND math.floor() METHOD BOTH BEHAVE SAME..
# INTEGER DIVISION (//) CONCEPT:
# ALWAYS ROUNDS DOWN (TOWARDS NEGATIVE INFINITY) BY DISCARDING THE DECIMAL PART

# For positive numbers
print(7 // 2)   # Output: 3 (7÷2 = 3.5 → discards .5)
print(9 // 2)   # Output: 4 (9÷2 = 4.5 → discards .5)
print(6 // 2)   # Output: 3 (6÷2 = 3.0 → exact division)
print(7//3)     # Output: 2 (7÷3 = 2.3 → discards .3)

# For negative numbers
print(-7 // 2)  # Output: -4 (-7÷2 = -3.5 → rounds DOWN to -4)
print(-9 // 2)  # Output: -5 (-9÷2 = -4.5 → rounds DOWN to -5)
print(-6 // 2)  # Output: -3 (-6÷2 = -3.0 → exact division)
print(-7//3)    # Output:  2 (-7÷3 = 2.3 → rounds DOWN TO -3)

# Mixed cases
print(11 // 3)  # Output: 3 (11÷3 = 3.666... → discards decimal)
print(-11 // 3) # Output: -4 (-11÷3 = -3.666... → rounds DOWN to -4)

# INTEGER DIVISION (//):
# ALWAYS ROUNDS DOWN TO THE NEAREST INTEGER (FLOOR DIVISION).
# FOR POSITIVE NUMBERS, IT SIMPLY DISCARDS THE DECIMAL PART.
# FOR NEGATIVE NUMBERS, IT ROUNDS TOWARDS NEGATIVE INFINITY.
# RESULT IS ALWAYS AN INTEGER, NEVER A FLOAT.
# ALSO CALLED "FLOOR DIVISION" BECAUSE IT ACTS LIKE math.floor().

# NOTE: If we single '/' then answer always in float even for 6 / 2 = 3.0