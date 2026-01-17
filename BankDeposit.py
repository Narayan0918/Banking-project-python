import mysql.connector as mc
def deposit():
    try:
        conobj = mc.connect(host="127.0.0.1",
                            user="root",
                            password="1234",
                            use_pure=True,
                            database = "bank")
        curobj = conobj.cursor()
        print()
        print("-"*50)
        accno = int(input("Enter the account number to deposit the amount: "))
        dq = f"select balance from accountholders where ACC_Number = {accno}"
        curobj.execute(dq)
        print()
        records = curobj.fetchall()
        if(len(records)==0):
            print("\tAccount Does not exist")
        else:
            for record in records:
                print(f"Current balance=> {record[0]}")
                print()
            print()
            try:
                depAmmount = float(input("Enter the ammount you want to deposit: "))
            except ValueError:
                print("Please enter correct ammount to deposit")
            else:
                if depAmmount <=0:
                    print("Cannot deposit Zero or Negative ammount")
                else:
                    dep = f"update accountholders set balance = {record[0]+depAmmount} where ACC_Number = {accno}"
                    curobj.execute(dep)
                    print()
                    curobj.execute(dq)
                    record = curobj.fetchone()
                    if(len(record)==0):
                        print("\tNo Records Found in Table")
                    else:
                        print("-" * 50)
                        print(f"Updated balance=> {record[0]}")
                        print()

                    conobj.commit()
    except mc.DatabaseError as db:
        print("Problem in MySQL DB:", db)
    except ValueError:
        print("Please enter correct account number -- try again")

#Main Program
# deposit()