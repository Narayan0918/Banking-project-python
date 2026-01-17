#CreateBankDatabase.py
#Program for creating a Data Base--bank and creating table accounts
#----------------------------------------------------------------------------------------------------------------------------------------------------
#creating a new database for Bank ----> execute once
import mysql.connector as mc
def createdatabase():
    try:
        conobj = mc.connect(host="127.0.0.1",
                            user="root",
                            password="1234",
                            use_pure=True)
        curobj = conobj.cursor()
        dq="create database bank"
        curobj.execute(dq)
        print("Database created in MySQL successfully")
    except mc.DatabaseError as db:
        print("Problem in MySQL DB:", db)

#Main Program
# createdatabase()

#----------------------------------------------------------------------------------------------------------------------------------------------------
#creating a new Table for Account Holders ----> execute once

def createTable():
    try:
        conobj = mc.connect(host="127.0.0.1",
                            user="root",
                            password="1234",
                            use_pure=True,
                            database = "bank")
        curobj = conobj.cursor()
        dq="create table accountholders(ACC_Number bigint(18) primary key,customer_name varchar(30) not null, balance int not null default 0,pin int(6),Bank_name varchar(15) not null)"
        curobj.execute(dq)
        print("Account holders Table created in MySQL successfully")
    except mc.DatabaseError as db:
        print("Problem in MySQL DB:", db)

#Main Program
# createTable()

#----------------------------------------------------------------------------------------------------------------------------------------------------
#Dropping/Deleting the Table of Account Holders ----> execute once if needed

def dropTable():
    try:
        conobj = mc.connect(host="127.0.0.1",
                            user="root",
                            password="1234",
                            use_pure=True,
                            database = "bank")
        curobj = conobj.cursor()
        dq="drop table accountholders"
        curobj.execute(dq)
        print("Table droped successfully")
    except mc.DatabaseError as db:
        print("Problem in MySQL DB:", db)

#Main Program
# dropTable()
