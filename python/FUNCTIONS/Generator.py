# GENEREATOR : ONE ITEM AT A TIME LIKE VENDING MACHINE 

def vending(): 
    juices=['COC','ORANGE','COLD COFFIE','LEMON TEA'] 
    
    for items in reversed(juices): # NOTE : CREATE COMMENT ON IT IS GIVEN AT TOP IN CHAT-GPT..
        yield f'ITME PROCEEDING.. {items}'
        
# ---------------------------------------------------------------------------------------------------------------------------------------------------------------
# NOTE: USE OF YEILD IN PINK..
        
'''yield gives one item and pauses.

On the next next(), it resumes after the last yield.

When the function reaches the end, it raises StopIteration.'''

machine=vending() # STORE ALL ITEMS ONE AT A TIME BY MAINTAINING ORDER FROM {FIRST -> LAST} OR {LAST -> FIRST}

# iterating the items with next() FOR ONLY TWO ELEMENT
print(machine) # returns <generator object vending at 0x0000012B82DEC380> 

# NOTE :# <generator object vending at 0x...> → Think of this as the actual vending machine in memory.
# It already contains the logic (operations) and the elements to produce.
# But you can’t directly “tap” (call) the machine to get the items instantly.
# You must operate it using certain steps like:
#   - next(machine) → to get the next element one at a time
#   - or loop through it (for item in machine:) → to get all elements until empty


print(next(machine))
print(next(machine))

list = [87,9,6,8]
for i in iter(list):
    print(next(i))
    
# Why above loop it doesn’t work..
# iter(nums) creates an iterator.

# In the loop, i is not the iterator — it is the value you get from that iterator (87, then 9, then 6, then 8).

# Since i is just a number, next(i) fails — because numbers are not iterators.

# 💡 Think vending machine:

# iter(nums) = the machine

# i = the snack you got from the machine

# next(i) = you’re trying to press the “next” button on a snack — which makes no sense.

# ---------------------------------------------------------------------------------------------------------------------------------------------------------------


# GENERATING ONLY ONE ITEM..
def vending(selected):
    juices = ['COC', 'ORANGE', 'COLD COFFEE', 'LEMON TEA']
    
    for item in juices:
        if item == selected:  # Check if it's the requested juice
            yield f'ITEM PROCEEDING.. {item}'
            break  # Stop after yielding one item

machine = vending('ORANGE')  # Select only 'ORANGE'

print(next(machine))  # Will return only 'ORANGE'


# ---------------------------------------------------------------------------------------------------------------------------------------------------------------


StreetFlavours = {'ORGANE LAYS','KURKURE','CHTAKA PATAKA','TEDE-MEDE'} # SETS NOT FOLLOWED ORDER.. USE LIST
# Display items with numbers
for number, item in enumerate(StreetFlavours, 1):
    print(f"{number}: {item}")

# Take user input and convert to integer
input_item = int(input('CLICK THE NUMBER OF WHICH ITEM YOU WANT: '))

def vending():
    for number, item in enumerate(StreetFlavours, 1):
        if number == input_item:
            return item
    return "Invalid Selection!"

# Get the item
selected_item = vending()
print(f"HERE'S YOUR ORDER: {selected_item}")
