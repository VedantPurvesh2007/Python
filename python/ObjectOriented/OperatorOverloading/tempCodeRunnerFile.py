# THIS IS THE NORMAL USE..
class BOOK:
    def __init__(self, pages):
        self.pages = pages

    def __add__(self,other_object):
        return self.pages + other_object.pages

b1 = BOOK(100)
b2 = BOOK(150)

end_Result = b1 + b2 # -> THIS IS EQUAL TO INTERNALLY b1.__sub__(b2) SO,IN {self -> b1 HAS PASS} AND IN {'other_object' -> HAD b2}
# ->{DETAIL EXPLANATION IS GIVEN IN FILE OF OperatorOverloading.}

print(F'END RESULT OF TWO REFERNCE VARIABLE OF TWO OBJECTS IS -> {end_Result}')
