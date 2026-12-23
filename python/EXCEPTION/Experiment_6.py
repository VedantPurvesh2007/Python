# Basic problem! What if on handling error on except block i don't want to handle with any instruction just want to okay if error happens then instead of long messy error i'll handle in except block but, not doing handling like just pass it.. means handle exception but, not do anyting..

# like this below..
while True:
    try:
        x = int(input("'What's x is:"))
    except ValueError:
        pass
    else:
        break
    
print('x is->',x)

# But, it's just mechanism of python, if you want to instruct properly then must use like we done on experiment_6 and experiment_5..