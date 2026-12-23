# Coustom module..

def main():
    hello("world")
    goodbye("world")
    
def hello(name):
    print(f"hello, {name}")
    
def goodbye(name):
    print(f"goodbye, {name}")

# Uncomment main()  
# main() 

# But this is not a correct way to call although is correct! Let's dive in what do i mean, so if this file is imported by another file to get the specific functions from it. So how the flow would be first main() will run automatically gets call whenever the file is get loaded by python,main() is going to called.

# So, that same thing is happening wiht say.py file where say.py file is import Sayings file{from Saying import hello} that means go to that module, sayings.py, read from top to bottom ,left to right and then import specifically the 'hello() function'.So unfortuentently while reading file form top to bottom and left to right the last line of code which calls the main() no matter what,It will call!

# I need to do one think that main() only runs when exact that file script is run and it will not run when another file is trying to load in it's script.{NOTE: WE CAN APPLY THIS IN ANY CODE IS CRUCIAL}

# ------------------------------------------------------------------------------

if __name__ == "__main__":
    main()
    
# __name__ is a special variable whose values is automatically set by Python to be "__main__" as above mention quote-unquote when we run a file from the command line as by running {Python Sayings.py}.So, if run this 'Sayings.py' file with this method it will still works as before because __name__ will be automatically set to "__main__" when we run this file using {{Python Sayings.py}}.

# But notice: __name__ is not going to be set to quote-unquote(""), "__main__" <-like this.It's going to be set to something else, may be the name of that module of file who trys to load this file on there codespace or script.