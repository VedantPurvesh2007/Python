def outer(func):
    print('HI')
    func()
    print('Bye!')
    return outer

@outer # THIS LINE ALWAYS RUN AND GIVE CORRECT OUTPUT..
def say(): # @outer == say=outer(say)
    print('VEDANT')
    
# NOTE: say(say) IF I DO THIS say <- i'm calling outer() <- function but, to call it i need one argument which would be orignal say() on line 8 and address of it has gone because of @outer decorator it has return outer in first iteration when program first time reach in line 7 and outer() <- funciton has return outer <- itslef.... because this confusion we use 'two function' <- in decorator to avoid this coinflict and this example is given in below....
    


''' EXPLAINATION..

WHY WE NOT USE ONLY ONE FUNCTION BECAUSE..

AT THE FIRST TIME IT WILL RUN PROPERLY DUE TO @outer WHICH IS EQUAL TO IF WE NOT WRITE @outer IS {say=outer(say)}.
BUT, WHILE CALLING THE say() AGIAN WILL HAVE A INFINITE LOOP BECAUSE say() IS NOTHING BUT,outer() SO, IT WILL PRINT 'HI' AND WHILE THE TIME OF
func() IT PREVIOUSLY say() function BUT, NOW IT REPLACE BY outer() SO, IT WILL PRINT 'HI' AND AGAIN STUCK IN func() WHICH MEANS OUTER() AND AGAIN SAME,WILL RUN INFINITLY..'''

# THE SOLUTION OF THIS IS BELOW TO USE TOW NESTED FUNCTIONS..

# ----------------------------------------------------------------------------------------------------------------------------------------------------------

'''WHY THIS IS GOOD THEN ABOVE..

BECAUSE, WE HAVE TWO FUNCTION AND BENEFIT OF IT IS WHILE THE FIRST CALL OF @outer IT WILL PRINT THE THING WHICH IS THERE,BUT, 
THE SECOND TIME WE CALL d() IT NOT A INFINITE LOOP BECAUSE WHAT HAPPEN AFTER THE FIRST CALL WITH @outer d() HAD REPLACE WITH wrapper() SO,IT DIRECTLY 
GO TO wrapper() AND WILL PRINT FIRST MESSAGE AND TIME OF FUN() INNER FUNCTION WILL STORE THE REFERENCE OF FUNCTION WHICH IS USED FIRST WHICH IS d() AND d() GETS
CALL WITHOUT ANY INFINITE LOOP AND THEN OBVIOUSLY LAST MESSAGE WILL PRINT..'''


'''
HOW wrapper() FUNCTION WILL RUN..?
-> AT THE FIRST TIME OF OF EXECUTING THE PROGRAM WITHOUT CALLING THE ANY FUNCTION,WHAT I MEAN IS BEYOND @outer FUNCTION WE NOT CALL THE ANY FUNCTION SO, THE EXECUTION FLOW WILL BE IT JUST GO TO outer(fun) BECAUSE OF @outer AND THEN IT WILL NOT GO DIRECTLY TO wrapper() FUNCTION BECAUSE IT HAD NOT CALL BY ANYONE ,SO, CODE WILL SIMPLY RETURN wrapper() REFERENCE AND THEN IF WE CALL AGAIN d() WHICH IS NOW STORING wrapper() FUNCTION REFERENCE SO, IT WILL NOW GO TO wrapper() AND THEN IT WILL EXECUTE...
'''


def outer(fun):
    def wrapper(): # now,by this funciton address of external fucntion in this case is 'd()'<- will not gone like the above example because in that example the main outer() <- function is returning itslef and becasue of that first iteration the address and reference of orignal external function 'd() or say()' <- in above it gets gone but, by now, inner function wrapper() <- in this example,so, the address of external function will not gone even after first iteration because at first iteration itslef it's returning inner function wrapper() and so, address of orignal external function would be safe and in record..
        print("Something is happening before the function is called.")  # Added behavior
        fun() # EVEN IF D() GETS WRAPPER, WRAPPER() HAVE ACCESS OF TO fun() BECAUSE INNER FUNCTION STORES THE REFERENCE OF ANY-THING OF OUTER()/
        print("Something is happening after the function is called.")
    return wrapper

@outer
# d = outer(d)
def d():
    print('vedant..')

# d=outer(d) THIS IS EQUAL TO @outer
# d=wrapper

d()