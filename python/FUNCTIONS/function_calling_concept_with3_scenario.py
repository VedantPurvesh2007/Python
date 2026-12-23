"""
File: function_order_experiments.py
Concept: Understanding Interpreter Flow (Line-by-Line Execution)
"""

print("--- STARTING EXPERIMENTS ---")

# ======================================================
# SCENARIO 1: The Standard Way (Definition BEFORE Call)
# ======================================================
print("\n--- SCENARIO 1: Correct Order ---")

# 1. Python reads this line. It sees 'def'. 
#    It saves the name 'solve_problem_one' into memory (RAM).
#    It does NOT run the code inside yet.
def solve_problem_one():
    print("   [Success] Problem 1 solved!")

# 2. Python reads this line. It sees a function call '()'.
#    It checks its memory: "Do I know a 'solve_problem_one'?"
#    Yes, it was defined in step 1. So, it jumps up and runs it.
solve_problem_one()


# ======================================================
# SCENARIO 2: The Crash (Call BEFORE Definition)
# ======================================================
print("\n--- SCENARIO 2: The Error (Uncomment next line to see crash) ---")

# 1. Python reads this line first. 
#    It immediately checks memory: "Do I know 'solve_problem_two'?"
#    NO. It hasn't read the definition yet because it's further down.
#    RESULT: CRASH (NameError). The script stops here.

# solve_problem_two()  # <--- UNCOMMENT THIS LINE TO TEST THE CRASH

# 2. Python never reaches this line if the crash happens above.
def solve_problem_two():
    print("   [Fail] You will never see this print if the error occurs.")


# ======================================================
# SCENARIO 3: The 'Main' Function Solution
# ======================================================
print("\n--- SCENARIO 3: Using a Main Function (Why this works) ---")

# 1. Python reads this definition but,not read inside function that's why error has not occur . So, then It saves 'main_function' to memory.
#    IMPORTANT: It does NOT check if 'helper_function' exists yet. 
#    It only checks the code inside the function when the function is actually RUN.
def main_function():
    print("   [Start] Inside Main. About to call helper function...")
    # At this specific moment (when main runs), Python needs helper function to exist.
    helper_function() 

# 2. Python reads this definition. Saves 'helper_function' to memory.
def helper_function():
    print("   [Success] Helper function found and executed!")

# 3. NOW we call main.
#    Because we are at the bottom of the file, Python has already read 
#    BOTH definitions (Step 1 and Step 2). 
#    So when main tries to find helper, it is already in memory.
main_function()

print("\n--- END OF EXPERIMENTS ---")