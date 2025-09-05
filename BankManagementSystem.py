# ==============================
#  BANK MANAGEMENT SYSTEM 
# ==============================

# Importing MySQL connector for database connection
import mysql.connector as c

# Establishing connection with MySQL database
con = c.connect(host='localhost',
                user='root',
                password='12345',
                database='bank_management')

# Creating cursor object to execute SQL queries
cursor = con.cursor()

# Create database if it does not exist
cursor.execute("create database if not exists bank_management")

# Select the database
cursor.execute("use bank_management")

# Create table if it does not exist
# Table name: bank_records
# Columns: Accno (Primary Key), Name, Mob (Unique), Balance
cursor.execute("""create table if not exists bank_records(
                    Accno integer primary key,
                    Name varchar(30),
                    Mob char(10) unique,
                    Balance integer)""")
# Run the menu continuously until the user chooses to exit
while True:
    # Printing menu header
    print('*' * 80)
    print(" " * 26, end="")
    print("BANK MANAGEMENT SYSTEM\n")
    print('*' * 80)

    # Display menu and take user choice
    ch = int(input("1->OPEN ACCOUNT\n"
                   "2->CASH DEPOSITE\n"
                   "3->CASH WITHDRAWL\n"
                   "4->ACCOUNT STATEMENT\n"
                   "5->MODIFY ACCOUNT\n"
                   "6->EXIT\n"
                   "ENTER YOUR CHOICE: "))

    # 1. OPEN ACCOUNT
    if ch == 1:
        accno = int(input("Enter 5 digit Account Number: "))
        name = input("Enter Account Holder's Name: ")
        mob = input("Enter Registered Mobile Number: ")   
        bal = int(input("Enter Opening Balance: "))

        # Insert new account into bank_records table
        query = "insert into bank_records values({},'{}','{}',{})".format(accno, name, mob, bal)
        cursor.execute(query)
        con.commit()   # Save changes to database
        print("\nAccount Opened Successfully...")

    # 2. CASH DEPOSITE
    elif ch == 2:
        account = int(input("Enter Account Number: "))
        deposite = int(input("Enter Amount to Deposit: "))

        # Update balance by adding deposit
        query = "update bank_records set Balance=Balance+{} where Accno={}".format(deposite, account)
        cursor.execute(query)
        con.commit()   # Save changes to database
        print("\nAmount Deposited Successfully")

    # 3. CASH WITHDRAWL
    elif ch == 3:
        account = int(input("Enter Your Account Number: "))
        withdraw = int(input("Enter Withdrawal Amount: "))

        # Update balance by subtracting withdrawal
        query = "update bank_records set Balance=Balance-{} where Accno={}".format(withdraw, account)
        cursor.execute(query)
        con.commit()   # Save changes to database
        print("\nAmount Withdrawn Successfully")

    # 4. ACCOUNT STATEMENT
    elif ch == 4:
        acc = int(input("Enter Your Account Number: "))

        # Fetch account details
        query = "select * from bank_records where Accno={}".format(acc)
        cursor.execute(query)
        data = cursor.fetchone()   # Fetch single row

        if data:
            # If account exists, display details
            print("Search Record Found =", data)
            print('=' * 80)
            print("Account Details Are:\n")
            print("Account Number =", data[0])
            print("Name Of Account Holder =", data[1])
            print("Registered Mobile Number =", data[2])
            print("Account Balance =", data[3])
            print('=' * 80)
        else:
            # If account not found
            print("\nAccount Number not found.")

    # 5. MODIFY ACCOUNT
    elif ch == 5:
        ac = int(input("Enter Your Account Number: "))
        name = input("Enter New Name: ")
        mob = input("Enter New Mobile Number: ")

        # Update customer details
        query = "update bank_records set Name='{}', Mob='{}' where Accno={}".format(name, mob, ac)
        cursor.execute(query)
        con.commit()   # Save changes to database
        print("\nCustomer's Records Updated Successfully")

    # 6. EXIT
    elif ch == 6:
        print("Exiting... Thank you for using Bank Management System! ")
        break

    # INVALID INPUT HANDLING
    else:
        print("Invalid Choice! Please try again.")
