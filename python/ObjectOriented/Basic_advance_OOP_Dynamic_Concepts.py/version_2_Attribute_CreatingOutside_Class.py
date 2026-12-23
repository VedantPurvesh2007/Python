# Version 2 which asked and solves about this question -> what if having constructor already in class and add extranal constructor with attached with __init__ ? on version_2_Attribute_CreatingOutside_Class.py
class A:
    # 1. The ORIGINAL Internal Constructor
    def __init__(self, name):
        print(f"--> [OLD] Internal Logic Running: Name is {name}")
        self.name = name


# Test the Original
print("--- Creating Object BEFORE Overwrite ---")
obj1 = A("ORIGINAL")


# 2. Define the NEW External Constructor
def NEW_CONSTRUCTOR(self, name):
    print(f"--> [NEW] External Logic Running: Name is {name} (I took over!)")
    self.name = name


# 3. The Overwrite
A.__init__ = NEW_CONSTRUCTOR


"""
-------------------------------------------------------------------------
WHAT HAPPENED TO THE OLD CONSTRUCTOR?
-------------------------------------------------------------------------
It is Gone. Lost.
Once you run the line 'A.__init__ = ...', the class forgets the original 
code existed. Any object you create after that line will use the new logic.

COMPARISON TABLE:
+---------------------------+-----------------------+-----------------------------+
| Action                    | Result                | Analogy                     |
+---------------------------+-----------------------+-----------------------------+
| Defining internal __init__| Default behavior set. | You typed a document.       |
| A.__init__ = EXTERNAL     | REPLACED.             | You hit "Save As" and       |
|                           |                       | overwrote the file.         |
| obj1 (Created Before)     | Keeps old data/logic. | Printed copy of the old doc.|
| obj2 (Created After)      | Uses new data/logic.  | Printed copy of the new doc.|
+---------------------------+-----------------------+-----------------------------+
"""

# Test the New Logic
print("\n--- Creating Object AFTER Overwrite ---")
obj2 = A("REPLACEMENT")
