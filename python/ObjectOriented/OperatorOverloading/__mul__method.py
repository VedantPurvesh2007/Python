# 💡 1️⃣ Normal Use of __mul__()
# Multiplying pages between two books.
class BOOK:
    def __init__(self, pages):
        self.pages = pages

    def __mul__(self, other_object):
        return self.pages * other_object.pages # I KNOW THIS IS USELESS LOGIC BUT, THE IDEA IS TO WHAT WE DO WITH THE METHOD IS THAT..
     

b1 = BOOK(100)
b2 = BOOK(5)

end_result = b1 * b2  # Internally -> b1.__mul__(b2)

print(f'RESULT AFTER MULTIPLYING PAGES -> {end_result}')

# -----------------------------------------------------------------------------------------------------------------------------------------------------


#💡 2️⃣ Different Use of __mul__()
# Calculating total stock value by multiplying quantity with price.

class BOOK_CATEGORY:
    def __init__(self, CATEGORY, PRICE):
        self.CATEGORY = CATEGORY
        self.PRICE = PRICE

    def __mul__(self, quantity):
        total_value = self.PRICE * quantity
        return f"Total cost for {quantity} {self.CATEGORY} books = ₹{total_value}"

b1 = BOOK_CATEGORY('THRILLER', 2000)

end_result = b1 * 3  # Internally -> b1.__mul__(3)

print(f'END RESULT OF STOCK VALUE -> \n{end_result}')