# connecting to the database and performing the task 
from BankMenu import bankMenu
from BankAccountOpen import openaccount
from BankPinGenerateUpdate import pingenerate,pinupdate
from BankDeposit import deposit
from BankWithDraw import withdraw
from BankSearchCustomer import searchcustomer
from BankViewCustomers import viewcustomer,viewcustomers
from BankCloseAccount import accountclose


while(True):
    try:
        bankMenu()
        print()
        ch=int(input("Enter your choice: "))
        match(ch):
            case 1:
                openaccount()
            case 2:
                pingenerate()
            case 3:
                pinupdate()
            case 4:
                deposit()
            case 5:
                withdraw()
            case 6:
                searchcustomer()
            case 7:
                viewcustomer()
            case 8:
                viewcustomers()
            case 9:
                accountclose()
            case 10:
                print("\tThanks for Using This Project")
                break
            case _:
                print("\tYour Selection of Operation is wrong--try again")
    except ValueError:
        print("Invalid selection of choices --> Try again")