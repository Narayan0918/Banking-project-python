import mysql.connector as mc
def searchcustomer():
    try:
        conobj = mc.connect(host="127.0.0.1",
                            user="root",
                            password="1234",
                            use_pure=True,
                            database = "bank")
        curobj = conobj.cursor()
        print()
        print("-"*50)
        accno = int(input("Enter the account number to search customer:"))
        dq = f"select * from accountholders where ACC_Number = {accno}"
        curobj.execute(dq)
        print()
        record = curobj.fetchall()
        if(len(record)==0):
            print("\tCustomer does not exist")
            print("-"*50)
            print()
        else:
            print("\tCustomer exist --> Verified customer")
            print("-"*50)
            print()
    except mc.DatabaseError as db:
        print("\tProblem in Batabase =>",db)
    except ValueError:
        print("\tDon't enter alnums, str or symbols for Acc-No")


# searchcustomer()