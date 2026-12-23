# NOTE: If you want to although it feels with comment but, still (nonsense) do this {# NOTE: To run above print statement you need to type this...python Cs50Python\MODULE\sysModule\Name_of_file.py}

# Command-Line Arguments (CLA)

# Command-line arguments are a feature of Python (and most languages) that allow you to provide input at the moment of execution, rather than being prompted inside the program with input() funtion of python.

# Up until now, we’ve run our programs simply: {python hello.py}

# But we can actually provide any number of words or phrases after the filename for e.g., : {python hello.py David Malan}

# These words are passed directly into the program as inputs, meaning we no longer have to manually prompt the user while the code is running.

# -------------------------------------------------------------------------------

# To leverage this, we use the sys module. Short for "system," sys gives us access to various variables and functions specifically related to the system environment and the commands we type into the terminal.But, we're going to focus on something a little more specific, namely called '{sys.argv}'.

# It turns out in the sys module in python, there is a 'variable' that just magically exist for us called 'argv'.It stands for argument vector which is a fancy way of describing the list of all of the words that the human typed in at their prompt along with file name before they hit enter in console.

# All of those are seemingly magically provided to us via python in a variable called 'sys.argv'. NOTE: This variable is a list, which means that the first element is going to be the first word that you type. The second element is going to be the second word that we typed in, so forth.so 'argv' will work as an normal list like we use normally in programs.

# -------------------------------------------------------------------

# One question which is asked by sys.argv at the end of concept, that is {Why do we use them,are they literally user friendly?} Ans -> They are little user friendly to people who aren't in this room to be honest, but as we learn more and more about programming and more about commmand line arguments, it will become more comfortable with and tend to prefer the ability to customize commands using these command line arguments why?Productivity! by these we try to automate with these.