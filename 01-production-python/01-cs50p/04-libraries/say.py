import cowsay
import sys
from sayings import hello
from sayings import goodbye

if len(sys.argv) == 2:
    def CowSayName():
        cowsay.cow("Hello, " + sys.argv[1]) # A cow says your name.
    def TrexSayName():
        cowsay.trex("Hello, " + sys.argv[1]) # A T-rex says your name.
    def sayhello():
        hello(sys.argv[1])
    def saygoodbye():
        goodbye(sys.argv[1])
    
    #CowSayName()
    #TrexSayName()
    sayhello()
    saygoodbye()