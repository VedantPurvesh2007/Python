# 4. Constructor Polymorphism
class BirdWithInit:
    def __init__(self):
        print("Bird constructor called.")
        
    def __init__(self, var1, var2):
        self.var1 = var1;
        self.var2 = var2;
        

class CowWithInit(BirdWithInit):
    def __init__(self):
        super().__init__()  # Calls parent constructor explicitly
        print("Cow constructor called.")

cow_obj = CowWithInit()

