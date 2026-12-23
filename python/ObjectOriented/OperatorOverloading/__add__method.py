# THIS IS THE NORMAL USE..
class BOOK:
    def __init__(self, pages):
        self.pages = pages

    def __add__(self,other_object):
        return self.pages + other_object.pages

b1 = BOOK(100)
b2 = BOOK(150)

end_Result = b1 + b2 # -> THIS IS EQUAL TO INTERNALLY b1.__add__(b2) SO,IN {self -> b1 HAS PASS} AND IN {'other_object' -> HAD b2}
# ->{DETAIL EXPLANATION IS GIVEN IN FILE OF OperatorOverloading.}

print(F'END RESULT OF TWO REFERNCE VARIABLE OF TWO OBJECTS IS -> {end_Result}')

# -----------------------------------------------------------------------------------------------------------------------------------------------------

# DIFFERENT USE OF __add()__ BUT, CRITICALLY

class BOOK_CATEGORY:
    def __init__(self, pages, CATEGORY, PRICE):
        self.pages = pages
        self.CATEGORY = CATEGORY
        self.PRICE = PRICE

    def __add__(self, other_object):
        total_pages = self.pages + other_object.pages
        increased_price = self.PRICE + ((other_object.PRICE * 1.5) / 100)

        return f"PRICE OF THRILLER IS INCREASED BY ITS ORIGINAL PRICE + 1.5% OF PHILOSOPHY CATEGORY.\nTOTAL PRICE = {increased_price}\nTOTAL PAGES = {total_pages}"

b1 = BOOK_CATEGORY(100, 'THRILLER', 2000)
b2 = BOOK_CATEGORY(150, 'PHILOSOPHY', 5500)

end_Result = b1 + b2  # Internally -> b1.__add__(b2)

print(f'END RESULT OF TWO OBJECTS IS -> \n{end_Result}')