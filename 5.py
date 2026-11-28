'''Define a class which has at least two methods:
getString: to get a string from console input
printString: to print the string in upper case.'''

class superman(object):             
    def __init__(self):
        self.s=""

    def getstring(self):
        self.s=input("enter string\n")

    def printstring(self):
        print(self.s.upper())

obj=superman()
obj.getstring()
obj.printstring()
