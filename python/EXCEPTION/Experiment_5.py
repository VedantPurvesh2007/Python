# Solution of experment-4 , which you'll get on last section of experiment-4 file with flow of execution also..

while True:
    try:
        x = int(input("'What's x is:"))
    except ValueError:
        print("x is not int!")
    else:
        break
    
print('x is->',x)

# The reason is more fruitful then experiment_4 because now print() statement only runs when everything is perfect in code and this is the additional feature in experiment-5

# Other detail about flow and other stuff then go on Experiment_4.py file in Exception folder..