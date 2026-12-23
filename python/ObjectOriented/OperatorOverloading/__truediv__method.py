# 🧠 Why __truediv__ and not __div__ -> (THIS IS OLD PYTHON) ?
# Term	Explanation
# __div__()	Used in Python 2 for division.
# __truediv__()	Used in Python 3 for true division (decimal result).
# __floordiv__()	Used for floor division (//) (integer result).

# -----------------------------------------------------------------------------------------------------------------------------------------------------

# 💡 Normal Use of __truediv__()
# Divide pages of two books:

class BOOK:
    def __init__(self, pages):
        self.pages = pages

    def __truediv__(self, other_object):
        return self.pages / other_object.pages

b1 = BOOK(300)
b2 = BOOK(150)

result = b1 / b2  # Internally -> b1.__truediv__(b2)
print(f"PAGE RATIO: {result}")

# -----------------------------------------------------------------------------------------------------------------------------------------------------

# 💡 Creative Use of __truediv__()
# If you treat division as splitting cost per page:

class BOOK_CATEGORY:
    def __init__(self, pages, price):
        self.pages = pages
        self.price = price

    def __truediv__(self, other_object):
        cost_per_page_self = self.price / self.pages # -> '/' always does true division (returns float).
        cost_per_page_other = other_object.price / other_object.pages
        return f"Cost Per Page Comparison:\nBook1: ₹{cost_per_page_self:.2f}\nBook2: ₹{cost_per_page_other:.2f}"

b1 = BOOK_CATEGORY(300, 600)
b2 = BOOK_CATEGORY(150, 450)

result = b1 / b2
print(result)

# NOTE: IN DIVISION METHOD __floordiv__ is remaning try few it work..