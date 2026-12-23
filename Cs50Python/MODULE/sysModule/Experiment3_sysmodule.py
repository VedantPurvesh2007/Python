#{ NOTE: To run above print statement you need to type this...
# python Cs50Python\MODULE\sysModule\Name_of_file.py} 


# Instead of using exception like past file what if we handle via conditonal statement and try to be more defensive.

import sys

# Uncomment to run
# if len(sys.argv) < 2: # len 1: filename will store , len 2: any phrase of word will store = len(2)
#     print("Two few arguments!")
# elif len(sys.argv) > 2:
#     print("Two many arguments!")
# else:
#     print("Hello my name is",sys.argv[1])

# So, here we are more defensive to take only two arguments of elements in list not less or not more then that.

# ----------------------------------------------------------------------------------------------------------------

# Now, let's see if we caan refine it a bit more by adding in some additional functionality that we get with module like the sys module. One of the things that 'David malan' don't love about this version of the code even though arguable it is now correct is that the essence(character) of my program which is just to print out the name tag, is relegated to this else clause.And that's fine logically, it's correct, but generally speaking, there is something nice about keeping all of your error handling sperate from the code that you really care about having all of these 'if','elif', perhaps at the top of your code that are checking to make sure that all of the data's expected.But then it would be nice if only for design sake not to hide in this else statement the actual code which is this ->,{print("Hello my name is",sys.argv[1])} that you care about.'David malan' prefer, for instance, to do something logicall like this..


# Check for errors at top

# Uncomment to run
# if len(sys.argv) < 2:
#     print("Two few arguments!")
# elif len(sys.argv) > 2:
#     print("Two many arguments!")
# # And then down here, print the actual code.
# print("Hello my name is",sys.argv[1])


# It would be nice if those are distinct blocks of code all of which are here left aligned.

# But, NOTE:problem!: Here eventhough i am checking at first and second if,elif block but, still at print statement we're blindly proceed to execute code and it will still raise an error if no word is found or typed in list index '1'.

# So it turns out there's better way to handle errors like this, what if we exit program prematurely so if user hasn't give data we want perhaps,we should just exit the program earlier.

# so, going ahead and do that we use one function of sys.exit() so if sys.exit() gets call then no anyother line of program will run before or after.

# Uncomment to run
if len(sys.argv) < 2:
    sys.exit("Two few arguments!")
elif len(sys.argv) > 2:
    sys.exit("Two many arguments!")

print("Hello my name is", sys.argv[1])

# next experiment4_sysmodule.py is would be based on one of the question which introduce with slicing experiment with sys.argv