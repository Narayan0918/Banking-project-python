import mysql.connector as mc
def  pingenerate():
    try:
        conobj = mc.connect(host="127.0.0.1",
                            user="root",
                            password="1234",
                            use_pure=True,
                            database = "bank")
        curobj = conobj.cursor()
        print()
        print("-"*50)
        accno = int(input("Enter the account number to generate pin: "))
        dq = f"select pin from accountholders where ACC_Number = {accno}"
        curobj.execute(dq)
        print()
        records = curobj.fetchall()
        if(len(records)==0):
            print("\tAccount Does not exist")
            print("-"*50)
        elif records[0][0]==None:
            try:
                pin = int(input("Enter the pin to set: "))
            except ValueError:
                print("Please enter only numeric value (max 6 digits)")
            else:
                dep = f"update accountholders set pin = {pin} where ACC_Number = {accno}"
                curobj.execute(dep)
                print("-" * 50)
                print(f"Pin generation succesful")
                print("-"*50)
                print()

                conobj.commit()
        else:
            print("pin already generated --- cannot generate pin again")
            print("-"*50)
    except mc.DatabaseError as db:
        print("Problem in MySQL DB:", db)
    except ValueError:
        print("Please enter correct account number -- try again")
        print("-"*50)

# pingenerate()

#----------------------------------------------------------------------------------------------------------------

def pinupdate():
    try:
        conobj = mc.connect(host="127.0.0.1",
                            user="root",
                            password="1234",
                            use_pure=True,
                            database = "bank")
        curobj = conobj.cursor()
        print()
        print("-"*50)
        accno = int(input("Enter the account number to update pin: "))
        dq = f"select pin from accountholders where ACC_Number = {accno}"
        curobj.execute(dq)
        # oldpin = int(input("Enter your old/previous pin: "))
        print()
        records = curobj.fetchall()
        if(len(records)==0):
            print("\tAccount Does not exist")
            print("-"*50)
        elif records[0][0] == None:
            print("Go to pin generation to generate your pin")
            print("-"*50)
            print()
        elif records[0][0]==int(input("Enter your old/previous pin: ")):
            try:
                pin = int(input("Enter the new pin to update: "))
            except ValueError:
                print("Please enter only numeric value (max 6 digits)")
            else:
                dep = f"update accountholders set pin = {pin} where ACC_Number = {accno}"
                curobj.execute(dep)
                print("-" * 50)
                print(f"Pin updation succesful")
                print("-"*50)
                print()

                conobj.commit()
        else:
            print("OLD PIN INCORRECT -- please enter the correct old-pin to update your pin")
            print("-"*50)
    except mc.DatabaseError as db:
        print("Problem in MySQL DB:", db)
    except ValueError:
        print("Please enter correct account number -- try again")
        print("-"*50)


# pinupdate()