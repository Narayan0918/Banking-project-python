import mysql.connector as mc
def accountclose():
    while(True):
        try:
            conobj = mc.connect(host="127.0.0.1",
                                user="root",
                                password="1234",
                                use_pure=True,
                                database = "bank")
            curobj = conobj.cursor()
            accno = int(input("Enter the account number: "))
            dq=f"delete from accountholders where ACC_Number = {accno}"
            curobj.execute(dq)
            taks = curobj.rowcount
            if (taks==0):
                print("Account does not exist for deletion")
            else:
                conobj.commit()
                print("Account deleted/closed successfully")
        except mc.DatabaseError as db:
            print("Problem in MySQL DB:", db)
            print("-"*50)
        except ValueError:
            print("Don't enter Alumns, str and symbols for account number and initial ammount ")
            print("-"*50)
        else: 
            break


#Main Program
# accountclose()