import mysql.connector
mydb = mysql.connector.connect(
    host = "localhost",
    user = "root",
    passwd = "password@123",
    database = "firstdb"
)

mycursor = mydb.cursor()
sqlformula = ("insert into residents (NAME, AGE) values (%s, %s)")
resident_all = [("suresh",32),
                ("mangesh",22),
                ("vijay",17),
                ("anil",50),
                ("sunil",63)]
mycursor.executemany(sqlformula, resident_all)
mydb.commit()
