#{ NOTE: To run below print statement you need to type this...
# python Cs50Python\MODULE\sysModule\Name_of_file.py}

import sys

# NOTE: Uncomment to run..
print("hello, my name is ", sys.argv[1])

# Here what if we don't type anything in console and try to runs as we usually does..

# This will cause (get) : {IndexError: list index out of range} if we not give(pass) any number of word , phrases.

# This is a most common mistakes in programming, whether we're using a list in python or arrays or vectors in other languages, is to try to access some element that does not exist.We try to go too far to the left or we try to go too far to the right in these list object of some values.

# So of course, the mistake here if we run (print("hell, my name is ", sys.argv[1])) and not pass any word so we'are assuming there's going to be something at 'location1' already! when really , it's 'location0'.That's the only one that has a value in a list.


# But, fixing this is not going to amount to doing this..

# NOTE: Uncomment to run..
# print("hello, my name is ", sys.argv[0])

# # If we execute this without giving any word so, it will give { hello, my name is  _.py } which is file_name and which is fine if we'are making a name tag for the program, but that's not of course, what our goal here is instead to print the number of words to be printed!.

# NOTE: IMPORTANT QUESTION 1..
# So, if the fix is not just to change the sys.argv[1] -> to -> sys.argv[0], how else might i handle this error? This index error that happens if the user just doesn't remember to or doesn't know to type their actual name or any other word at the prompt.

# So if we try handle this exception with 'exception' concept?

try:
    print("Hello, my name is", sys.argv[1])
except IndexError:
    print("Too few arguments")
# Try to run 1. "By not giving anything", 2. "By giving one word", 3. "By giving more than one word"

# If you want code more defensive where you strickly want just two elements in list for e.g., 1st {name of file} 2nd {One word after file name} so put it on conditional statement and handle accordingly.. and advantage of this version would be user themselves brock the program if something goes wrong.{will do at Experiment3_sysmodule.py}


# NOTE: IMPORTANT QUESTION 2..
# What if i want store number of words as an single element in place(any index) how we could do that?

# -> While if need to store something like above question , so we just need to put words in 'single or double quotes' after a file_name.
