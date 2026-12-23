# THIS IS THE NORMAL USE..
class BOOK:
    def __init__(self, pages):
        self.pages = pages

    def __sub__(self, other_object):
        return self.pages - other_object.pages

b1 = BOOK(200)
b2 = BOOK(50)

end_result = b1 - b2  # Internally -> b1.__sub__(b2)

print(f'RESULT AFTER SUBTRACTING PAGES -> {end_result}')

# -----------------------------------------------------------------------------------------------------------------------------------------------------

# Calculating the price difference and returning a descriptive message.

class BOOK_CATEGORY:
    def __init__(self, CATEGORY, PRICE):
        self.CATEGORY = CATEGORY
        self.PRICE = PRICE

    def __sub__(self, other_object):
        price_difference = abs(self.PRICE - other_object.PRICE)
        return f"The price gap between {self.CATEGORY} and {other_object.CATEGORY} is ₹{price_difference}."

b1 = BOOK_CATEGORY('THRILLER', 2000)
b2 = BOOK_CATEGORY('PHILOSOPHY', 5500)

end_result = b1 - b2  # Internally -> b1.__sub__(b2)

print(f'END RESULT OF PRICE DIFFERENCE -> \n{end_result}')