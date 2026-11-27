import mysql.connector as ms

try:
    conn=ms.connect(
        host="localhost",
        user='root',
        password='admin@123',
        connection_timeout=3)
     
    print("Connection Successful")
    conn.close()
except ms.Error as e:
    print("Error while connecting to MySQL", e)
