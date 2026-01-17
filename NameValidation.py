#NameValidation.py<---Module Name
from NameExcept import SpaceError, InvalidNameError,KeyBoardNameError
def validate(name): # name: "Guido6 Van Rossum"
    if name.isspace():
        raise SpaceError
    else:
        words=name.split() #words=["GUIDO","VAN","ROSSUM"]
        if(len(words)==0):
            raise KeyBoardNameError
        else:
            res=True
            for word in words:
                if(not word.isalpha()):
                    res=False
                    break
            if(res):
                return " ".join(words)
            else:
                raise InvalidNameError