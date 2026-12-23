# NOTE:DUCK TYPING EXPLANATION BELOW THE CODE.
class duck:
    @classmethod
    def fly(cls):
        print('DUCK IS FLYING..')

class airplane:
    @classmethod
    def fly(cls):
        print('PLANE IS FLYING..')

def start_journey(RESOURCE_TOFly):
    print('📍 JOURNEY STARTED...')
    print('✅ CHECKING RESOURCE...')
    
    # Get and print class name directly
    resource_name = type(RESOURCE_TOFly).__name__.upper() # BUT, I HAVEN'T GO DEEP INTO IT..
    print(f'RESOURCE IS {resource_name} SO...')
    
    # Just print the action based on class name
    RESOURCE_TOFly.fly() # this is equal to RESOURCE_TOFly.fly(RESOURCE_TOFly) -> internally
    print('🎯 REACHED DESTINATION!\n')

# CREATE OBJECTS
d = duck()
a = airplane()

# CALL
start_journey(d)
start_journey(a)


# --------------------------------------------------------------------------------------------------------------------------------
# =============================== DUCK TYPING EXPLANATION ===============================
# DUCK TYPING IS A PROGRAMMING CONCEPT WHERE THE OBJECT'S BEHAVIOR IS MORE IMPORTANT
# THAN ITS ACTUAL CLASS OR TYPE. PYTHON DOESN'T CARE ABOUT WHAT CLASS AN OBJECT BELONGS TO;
# IT ONLY CARES WHETHER THE OBJECT HAS THE REQUIRED METHODS OR ATTRIBUTES TO COMPLETE A TASK.
#
# EXAMPLE: len() FUNCTION
# len() WORKS ON STRINGS, LISTS, DICTIONARIES, TUPLES, ETC.
# PYTHON NEVER CHECKS "IS THIS A LIST?" OR "IS THIS A STRING?"
# IT ONLY CHECKS — "DOES THIS OBJECT HAVE A __len__() METHOD?"
# IF YES, IT WORKS. IF NOT, IT RAISES AN ATTRIBUTE ERROR.
#
# EXAMPLE: FILE OBJECTS
# IF A FILE-LIKE OBJECT HAS A write() METHOD, PYTHON TREATS IT LIKE A FILE, EVEN IF IT'S NOT.
#
# IN SHORT:
# IF AN OBJECT "QUACKS LIKE A DUCK AND WALKS LIKE A DUCK," PYTHON TREATS IT AS A DUCK.
#
# ADVANTAGES:
# 1️⃣ FLEXIBLE — NO NEED FOR STRICT TYPE CHECKING.
# 2️⃣ REDUCES CODE COUPLING.
# 3️⃣ ENCOURAGES INTERFACE-FOCUSED THINKING, NOT INHERITANCE-BOUND DESIGN.
#
# DIFFERENCE FROM JAVA:
# JAVA USES STRONG TYPING — OBJECT TYPE IS CHECKED AT COMPILE-TIME.
# PYTHON USES DUCK TYPING — OBJECT BEHAVIOR IS CHECKED AT RUNTIME.
# =======================================================================================
