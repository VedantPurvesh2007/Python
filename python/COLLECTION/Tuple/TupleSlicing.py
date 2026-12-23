# DEFINE A TUPLE
my_tuple = (10, 20, 30, 40, 50, 60, 70, 80)

# 1. SLICE A PORTION OF THE TUPLE
portion = my_tuple[1:5]  # ELEMENTS FROM INDEX 1 TO 4 (EXCLUSIVE OF 5)
print("SLICE A PORTION (1:5):", portion)  # OUTPUT: (20, 30, 40, 50)

# 2. SLICE FROM THE BEGINNING TO A SPECIFIC INDEX
start_slice = my_tuple[:3]  # ELEMENTS FROM START TO INDEX 2
print("SLICE FROM START TO INDEX 3:", start_slice)  # OUTPUT: (10, 20, 30)

# 3. SLICE FROM A SPECIFIC INDEX TO THE END
end_slice = my_tuple[4:]  # ELEMENTS FROM INDEX 4 TO THE END
print("SLICE FROM INDEX 4 TO END:", end_slice)  # OUTPUT: (50, 60, 70, 80)

# 4. SLICE WITH A STEP
step_slice = my_tuple[::2]  # EVERY SECOND ELEMENT
print("SLICE WITH STEP (EVERY 2ND ELEMENT):", step_slice)  # OUTPUT: (10, 30, 50, 70)

# 5. REVERSE THE TUPLE USING SLICING
reversed_tuple = my_tuple[::-1]  # ALL ELEMENTS IN REVERSE ORDER
print("REVERSED TUPLE:", reversed_tuple)  # OUTPUT: (80, 70, 60, 50, 40, 30, 20, 10)

# 6. NEGATIVE SLICING
negative_slice = my_tuple[-5:-2]  # ELEMENTS FROM 5TH LAST TO 3RD LAST
print("NEGATIVE SLICING (-5:-2):", negative_slice)  # OUTPUT: (40, 50, 60)

# 7. EMPTY SLICE (START >= STOP)
empty = my_tuple[5:3]  # INVALID RANGE, RETURNS AN EMPTY TUPLE
print("EMPTY SLICE (5:3):", empty)  # OUTPUT: ()

# 8. FULL SLICE (ENTIRE TUPLE)
full_slice = my_tuple[:]  # ALL ELEMENTS IN THE TUPLE
print("FULL SLICE:", full_slice)  # OUTPUT: (10, 20, 30, 40, 50, 60, 70, 80)
