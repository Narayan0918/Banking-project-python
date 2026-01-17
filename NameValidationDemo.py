#NameValidationDemo.py<---Main Program
from NameExcept import InvalidNameError, KeyBoardNameError,SpaceError
from NameValidation import validate
while(True):
    try:
        name=input("Enter your name: ")
        vname=validate(name) # Function call
    except InvalidNameError:
        print("\t{} Invalid Name-try Again".format(name))
    except SpaceError:
        print("\tDon'tEnter Space for Ur name-try Again")
    except KeyBoardNameError:
        print("\t{}U Must Ur Name-try Again".format(name))
    else:
        print("\t'{}' is Valid  Name".format(vname))
        break
