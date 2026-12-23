# NOTE: To run above print statement you need to type this...
# python Cs50Python\MODULE\sysModule\Experiment1_sysmodule.py Vedant , NOTE: Why 'Vedant' after {file name} which is explained this all over the concept below which belongs to 'sys' module..


# Experiment 1{Understanding how variable (sys.argv) works}.

import sys # This will give me access to use 'sys.agrv'.But how might i want to use it?

# Let's do this instead of writing a 'hello world' program which stops and look for input() function to run and ask with prompt 'what's the name is?let's go ahead and just expect that user will tells us when they run the python program 'file' itself , what their name is..  

# NOTE(Uncomment for visualize):print("hello, my name is",) # Over here our normal habit of calling input, storing the return value in a variable and passing in the name of that variable here, but here we instead jump to as follows..

print("hello, my name is", sys.argv[1]) # That's it! I'm going to have a program here that says {'Hello, my name is} followed by whatever is in sys.argv[1].

# And notice, this .argv again is a list and recall from our discussion of loops and in turn list we use this square bracket notation to get at the various elements inside of a list.


# NOTE : Instruction to go down now into terminal window and {python nameOfFile.py} But! this time rather than just hit enter and then wait for the program to prompt me for my name through input() function.instead..
# let me tell proactively write my name with by separating with space from name of the file so that now when i execute ' python nameOfFile.py VEDANT, i see on the screen the perfect output as aspected from .argv[1] who stores first element of word in it..list.

# ---------------------------------------------------------------------------------------------------------------------------- 

# Lets demonstrate what's going in sys.argv in line '9'.

# So, if we put 'vedant' or any other one word in terminal along with file name then clearly it will store in sys.argv[1].But it's one.In the past when we looked at loops,recall that we said that any list were zero indexing.That first element is zero '0' , The next element is one and then next element is two and so forth.

# And yet, here we'are treating it as though my name is at the start of the list one {sys.argv[1]}. well, let go through this question what is probably in sys.argv[0]?what is that first element in that list of sys.argv[0]?
# (Ans)-> well, while typing in console name of interpreter which is 'python' then we write name of file. And it turns out by convention, what python does, it stores in sys.argv[0] the {name of the file} that we'are executing followed by any number of other words that we type in sys.argv[1] or any other sys.argv[2] and so, forth according to number of words is storing in list of sys.argv.

# NOTE:Continue in experiment 2