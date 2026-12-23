# What if we put many words in command and access those word individually for sys.argv.
import sys

#---------------------------------------------------------
# if len(sys.argv) < 2:
#     sys.exit("To few arguments!")
    
# for word in sys.argv:# argv is alist variable of collection
#     print("hello, my name is",word)
#---------------------------------------------------------
   
# This above for loop we use to iterate word individually which is in sys.argv, but small bug over here, not as bug it will not just print the word which is typed-in command-line also it will give the name of the file.

# But that we look wrong what if we try to solve where not all elements or not file name of 'sys.argv' just selection portion of part.we can do with slicing(sub-set of list).

if len(sys.argv) < 2:
    sys.exit("To few arguments!")
    
for word in sys.argv[1:]:
    print("hello, my name is", word)

# This will give perfect part where file name will is not there.