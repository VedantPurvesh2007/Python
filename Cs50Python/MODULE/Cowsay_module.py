import cowsay as cs
import sys

if len(sys.argv) == 2:
    cs.cow("hello, "+sys.argv[1]) # by this cow will say hello to given name after file name
    cs.trex("hello, "+sys.argv[1]) # here dinasore will say hello to given name after file name