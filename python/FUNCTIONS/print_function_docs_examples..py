# ================================================================
# PRINT FUNCTION TEMPLATE..
# print(*OBJECTS, sep=' ', end='\n', file=sys.stdout, flush=False)
#
# OBJECTS → the values you pass inside print(...)
# SEP     → goes BETWEEN OBJECTS (only if 2 or more)
# END     → goes AFTER EVERYTHING (default is newline)
# ================================================================


# ------------------------------------------------
# EXAMPLE 1: ONE OBJECT ONLY
print('HELLO', end='!')
# TEACHING WALKTHROUGH:
# Step 1: Only one object → sep is NOT used at all.
# Step 2: end='!' replaces the newline at the end.
# Final Output → HELLO!
#
# COMMON CONFUSION: "Does end override sep here?"
# No. sep never even runs, because sep only works BETWEEN objects,
# and here we have just one object.


# ------------------------------------------------
# EXAMPLE 2: TWO OBJECTS (DEFAULT BEHAVIOR)
print('HELLO', 'WORLD')
# Step 1: Objects are 'HELLO' and 'WORLD'
# Step 2: sep=' ' (default space) goes between them
# Step 3: end='\n' (default newline) is appended
# Final Output → HELLO WORLD


# ------------------------------------------------
# EXAMPLE 3: CUSTOM SEP
print('HELLO', 'WORLD', sep='---')
# Step 1: Two objects → sep is used
# Step 2: sep='---' replaces default space
# Step 3: end still default newline
# Final Output → HELLO---WORLD


# ------------------------------------------------
# EXAMPLE 4: CUSTOM SEP + CUSTOM END
print('HELLO', 'WORLD', sep='-', end='END')
# Step 1: Objects joined with '-' → "HELLO-WORLD"
# Step 2: end='END' replaces newline
# Final Output → HELLO-WORLDEND


# ------------------------------------------------
# EXAMPLE 5: ORDER OF KEYWORDS DOESN’T MATTER
print('A', 'B', sep='+', end='END')
print('A', 'B', end='END', sep='+')
# TEACHING WALKTHROUGH:
# When you call print(...), Python doesn’t care about the order of
# keyword arguments like sep=... or end=.... It only looks at the names.
#
# So both lines behave exactly the same:
# Step 1: 'A' and 'B' joined with '+'
# Step 2: end='END' is appended at the end
# Final Output → A+BEND
# Final Output → A+BEND


# ------------------------------------------------
# EXAMPLE 6: SPACE BEFORE END
print('X', 'Y', 'Z', sep='-', end=' !')
# Step 1: Objects are 'X', 'Y', 'Z'
# Step 2: sep='-' glues them → "X-Y-Z"
# Step 3: end=' !' (space+!) is appended
# Final Output → X-Y-Z !
#
# COMMON CONFUSION: "Does Python secretly add a space before end?"
# Answer: No. The space only appears because YOU put it in end=' !'


# ------------------------------------------------
# "QUICK CHECK" STYLE TEACHING EXAMPLES

print('A', 'B', end='END', sep='+')
# Step 1: Objects are 'A' and 'B'
# Step 2: sep='+' goes between them → "A+B"
# Step 3: end='END' replaces newline
# Final Output → A+BEND

print('X', 'Y', 'Z', sep='-', end='!')
# Step 1: Objects are 'X', 'Y', 'Z'
# Step 2: sep='-' between each → "X-Y-Z"
# Step 3: end='!' replaces newline
# Final Output → X-Y-Z!
