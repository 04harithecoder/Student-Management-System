import sys
import os
from dotenv import load_dotenv
import mysql.connector

load_dotenv()

mydb = mysql.connector.connect(
    host='localhost',
    user='root',
    passwd=os.getenv('DB_PASSWORD')
)

crsr = mydb.cursor()

crsr.execute("""CREATE DATABASE IF NOT EXISTS School_mgmt_system""")
crsr.execute("""USE School_mgmt_system""")

# CREATING TABLES
crsr.execute("""
CREATE TABLE IF NOT EXISTS Student (
    rollno INTEGER PRIMARY KEY,
    name VARCHAR(25),
    age INTEGER,
    class VARCHAR(10),
    city VARCHAR(20)
)
""")

crsr.execute("""
CREATE TABLE IF NOT EXISTS Fees (
    rollno INTEGER,
    feedeposit INTEGER,
    term VARCHAR(3)
)
""")

# Insert Student
def stuInsert():
    crsr.execute("SELECT rollno FROM Student")
    print(*crsr, sep="\n")

    L = []
    roll = int(input("Enter the Roll Number which is not above: "))
    L.append(roll)

    name = input("Enter the Name: ")
    L.append(name)

    age = int(input("Enter Age of Student: "))
    L.append(age)

    classs = input("Enter the Class: ")
    L.append(classs)

    city = input("Enter the City of the Student: ")
    L.append(city)

    stud = tuple(L)

    sql = """INSERT INTO Student (rollno, name, age, class, city)
             VALUES (%s, %s, %s, %s, %s)"""

    crsr.execute(sql, stud)
    mydb.commit()


# View Student
def stuView():
    print("Select the search criteria:")
    print("1. Rollnumber")
    print("2. Name")
    print("3. Age")
    print("4. City")
    print("5. All")

    ch = int(input("Enter the choice: "))

    if ch == 1:
        s = int(input("Enter roll no: "))
        sql = "SELECT * FROM Student WHERE rollno = {}".format(s)

    elif ch == 2:
        s = input("Enter Name: ")
        sql = "SELECT * FROM Student WHERE name = '{}'".format(s)

    elif ch == 3:
        s = int(input("Enter age: "))
        sql = "SELECT * FROM Student WHERE age = {}".format(s)

    elif ch == 4:
        s = input("Enter City: ")
        sql = "SELECT * FROM Student WHERE city = '{}'".format(s)

    elif ch == 5:
        sql = "SELECT * FROM Student"

    else:
        print("Invalid choice")
        return

    crsr.execute(sql)
    res = crsr.fetchall()

    print("The Students details are as follows:")
    print("(Roll, Name, Age, Class, City)")

    for x in res:
        print(x)


# Fee Deposit
def feeDeposit():
    L = []

    roll = int(input("Enter the Roll number: "))
    L.append(roll)

    feedeposit = int(input("Enter the Fee to be deposited: "))
    L.append(feedeposit)

    term = input("Enter the Term of the fee: ")
    L.append(term)

    fee = tuple(L)

    sql = """INSERT INTO Fees (rollno, feedeposit, term)
             VALUES (%s, %s, %s)"""

    crsr.execute(sql, fee)
    mydb.commit()


# View Fee
def feeView():
    print("Please enter the details to view the fee details:")

    roll = int(input("Enter the Roll number: "))

    sql = """SELECT Student.rollno, Student.name, Student.class,SUM(Fees.feedeposit), Fees.term
                 FROM Student
                 INNER JOIN Fees ON Student.rollno = Fees.rollno
                 WHERE Fees.rollno = %s
                  GROUP BY Student.rollno, Student.name, Student.class, Fees.term
                  """

    crsr.execute(sql, (roll,))
    res = crsr.fetchall()

    for x in res:
        print(x)


# Remove Student
def removeStu():
    roll = int(input("Enter the Roll number of the student to be deleted: "))
    rl = (roll,)

    sql = "DELETE FROM Fees WHERE rollno = %s"
    crsr.execute(sql, rl)

    sql = "DELETE FROM Student WHERE rollno = %s"
    crsr.execute(sql, rl)

    mydb.commit()


# Menu
def MenuSet():
    print("\n===== SCHOOL MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Student")
    print("3. Deposit Fee")
    print("4. Remove Student")
    print("5. View Fee")
    print("6. Exit")

    try:
        userInput = int(input("Select an option: "))
    except ValueError:
        print("Please enter a valid number!")
        return

    if userInput == 1:
        stuInsert()
    elif userInput == 2:
        stuView()
    elif userInput == 3:
        feeDeposit()
    elif userInput == 4:
        removeStu()
    elif userInput == 5:
        feeView()
    elif userInput == 6:
        print("Thanks For Using !!")
        sys.exit()
    else:
        print("Invalid choice!")


# Run Again Loop
def runAgain():
    while True:
        MenuSet()
        runAgn = input("\nWant to run again? (Y/N): ")
        if runAgn.lower() == 'n':
            print("Exciting from code! GoodBye")
            break

runAgain()
