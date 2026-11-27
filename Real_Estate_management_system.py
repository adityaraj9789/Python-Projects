print('start')
print('before connection')
import os
import mysql.connector as ms

print('running file',os.path.abspath(__file__))
try:
    conn=ms.connect(
        host="127.0.0.1",
        user='root',
        password='admin@123',
        connection_timeout=3)
     
    print("Connection Successful")
    conn.close()
except ms.Error as e:
    print("Error while connecting to MySQL", e)

