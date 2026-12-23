class duck:
    @staticmethod
    def fly():
        print('DUCK IS FLYING..')

class airplane:
    @staticmethod
    def fly():
        print('PLANE IS FLYING..')
        

d = duck()
print(F'NAME OF CLASS ->{type(d).__name__}')    