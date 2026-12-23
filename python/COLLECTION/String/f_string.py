# WHAT'S NEW IN F-STRING  - The Colon : Part:

'''
The colon : is like giving instructions to Python on HOW to display the variable.
Basic structure:
python f'{variable:instructions}'
'''

# Think of it as: "Hey Python, take this variable, but display it THIS way"
# Examples to Understand:
number = 1234567

# Normal way (what you already know)
print(f"The number is {number}")
# Output: The number is 1234567

# NEW way - with colon and comma
print(f"The number is {number:,}")
# Output: The number is 1,234,567,
'''
Breaking It Down:

{number} = just show the number
{number:,} = show the number BUT add commas for readability'''

# More Examples:
money = 12345.67

print(f"Amount: {money}")           # Amount: 12345.67
print(f"Amount: {money:,}")         # Amount: 12,345.67
print(f"Amount: {money:,.2f}")      # Amount: 12,345.67


''' 
Let me break down .2f for you:
What .2f Means:

.2 = show exactly 2 decimal places
f = treat it as a float (decimal number)'''

# Examples:
number = 1293438.3456 # Works only for integers part..

print(f"{number}")       # 1293438.3456 (shows all decimals)
print(f"{number:,}")     # 1,293,438.3456 (It will also show all decimals)
print(f"{number:,.2f}")  # 1,293,438.35 (shows only 2 decimals)

'''
If question occur why like why dot (.) before {print(f"{number:.2f}")} 2f, is because to add only to numbers after dot(.) so, it more clear instruction..'''

