import mysql.connector as mc
def  viewcustomer():   #<----Single Customer
    try:
        conobj = mc.connect(host="127.0.0.1",
                            user="root",
                            password="1234",
                            use_pure=True,
                            database = "bank")
        curobj = conobj.cursor()
        print()
        print("-"*50)
        accno = int(input("Enter the account number to view customer:"))
        dq = f"select ACC_Number,customer_name,balance,Bank_name from accountholders where ACC_Number = {accno}"
        curobj.execute(dq)
        print()
        record = curobj.fetchall()
        if(len(record)==0):
            print("\tAccount Does not exist")
        else:
            print("Acc-Number | customer-name  |  balance  |  Bank-name")
            print("-"*70)
            for val in record[0]:
                print(f"{val}\t",end="\t")
            print()
            print("-"*70)
    except mc.DatabaseError as db:
        print("Problem in Batabase =>",db)
    except ValueError:
        print("Don't enter alnums, str or symbols for Acc-No")


# viewcustomer()

#-------------------------------------------------------------------------------------------------------------------------------

def viewcustomers():    #<----Multiple Customers
    try:
        conobj = mc.connect(host="127.0.0.1",
                            user="root",
                            password="1234",
                            use_pure=True,
                            database = "bank")
        curobj = conobj.cursor()
        print()
        print("-"*50)
        dq = f"select ACC_Number,customer_name,balance,Bank_name from accountholders"
        curobj.execute(dq)
        print()
        records = curobj.fetchall()
        headings = curobj.description
        if(len(records)==0):
            print("\tNo records found")
        else:
            for colname in headings:
                print(f"{colname[0]}    ",end="\t")
            print()
            print("-"*70)
            for record in records:
                for val in record:
                    print(f"{val}\t",end=" \t ")
                print()
                print("-"*70)
    except mc.DatabaseError as db:
        print("Problem in Batabase =>",db)
    except ValueError:
        print("Don't enter alnums, str or symbols for Acc-No")

# viewcustomers()