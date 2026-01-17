# import sys
# sys.path.append("F:\\Python\\Exception Handling\\User_Defined\\Name Validation")  ## you can add this modules 
# as packages if they are not present in the same working folder
#-----------------------------------------------------------------------------------------------------------------------
import mysql.connector as mc  # Database module
from NameExcept import SpaceError, InvalidNameError,KeyBoardNameError  ##name validation modules and functions
from NameValidation import validate ##name validation modules and functions
def openaccount():
    while(True):
        try:
            conobj = mc.connect(host="127.0.0.1",
                                user="root",
                                password="1234",
                                use_pure=True,
                                database = "bank")
            curobj = conobj.cursor()
            accno = int(input("Enter the account number: "))
            cname = validate(input("Enter the Customer name: "))
            initbal = int(input("Enter the initial balance you want to deposit: "))
            bankname = validate(input("Enter the Bank Name: "))
        except mc.DatabaseError as db:
            print("Problem in MySQL DB:", db)
            print("-"*50)
        except ValueError:
            print("Don't enter Alumns, str and symbols for account number and initial ammount ")
            print("-"*50)
        except InvalidNameError:
            print("Invalid Name-try Again")
            print("-"*50)
        except SpaceError:
            print("Don'tEnter Space for Ur name-try Again")
            print("-"*50)
        except KeyBoardNameError:
            print("You Must Ur Name - try Again")
            print("-"*50)
        else:
            dq=f"insert into accountholders(ACC_Number,customer_name,balance,Bank_name) values({accno},'{cname}',{initbal},'{bankname}')"
            curobj.execute(dq)
            conobj.commit()
            print("Account created successfully")
            print("-"*50)
            break


#Main Program
# openaccount()