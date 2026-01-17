import mysql.connector as mc
def withdraw():
    try:
        conobj = mc.connect(host="127.0.0.1",
                            user="root",
                            password="1234",
                            use_pure=True,
                            database = "bank")
        curobj = conobj.cursor()
        print()
        print("-"*50)
        accno = int(input("Enter the account number to withdraw the amount: "))
        dq = f"select customer_name,balance,pin from accountholders where ACC_Number = {accno}"
        curobj.execute(dq)
        print()
        records = curobj.fetchall()
        if(len(records)==0):
            print("\tAccount Does not exist")
        else:
            while(True):
                try:
                    if records[0][2] == int(input("Enter your pin: ")):
                        for record in records:
                            print(f"Account Holder => {record[0]}")
                            print(f"Current balance => {record[1]}")
                        print()
                        try:
                            withdrawAmmount = float(input("Enter the ammount you want to withdraw: "))
                        except ValueError:
                            print("Please enter correct ammount to deposit")
                        else:
                            if withdrawAmmount>0:
                                if record[1]>=withdrawAmmount:
                                    dep = f"update accountholders set balance = {record[1]-withdrawAmmount} where ACC_Number = {accno}"
                                    curobj.execute(dep)
                                    print()
                                    curobj.execute(dq)
                                    print(f"Amount {withdrawAmmount} debited from Acc-No {accno}")
                                    record = curobj.fetchone()
                                    print("-"*50)
                                    print(f"Remaining balance=> {record[1]}")
                                    print()

                                    conobj.commit()
                                    break
                                else:
                                    print("Insufficient Balance")
                                    break
                            else:
                                print("Cannot withdraw Zero or Negative ammount")
                                print("-"*50)
                    else:
                        print("Incorrect pin -- try again")
                        print("-"*50)
                        print()
                except ValueError:
                        print("Don't enter Alnums,str or symbols for pin -- try again")
                        print("-"*50)
                        print()
                
    except mc.DatabaseError as db:
        print("Problem in MySQL DB:", db)
    except ValueError:
        print("Please enter correct account number")

#Main Program
# withdraw()