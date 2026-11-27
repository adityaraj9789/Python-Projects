import mysql.connector as ms
import tabulate

print("""
======================================
   Real Estate Property Management
======================================
""")

pd = input("Enter MySQL password: ")

try:
    cn = ms.connect(host="localhost", user="root", password=pd)
    cur = cn.cursor()
    print("✅ Connected to MySQL successfully.")

    # Create database
    cur.execute("CREATE DATABASE IF NOT EXISTS real_estate_db")
    cur.execute("USE real_estate_db")

    # Create Owners table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS owners (
            owner_id INT PRIMARY KEY,
            name VARCHAR(50),
            mobile VARCHAR(15),
            city VARCHAR(50)
        )
    """)

    # Create Buyers table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS buyers (
            buyer_id INT PRIMARY KEY,
            name VARCHAR(50),
            mobile VARCHAR(15),
            city VARCHAR(50),
            interested_city VARCHAR(50)
        )
    """)

    # Create Properties table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS properties (
            pid INT PRIMARY KEY,
            name VARCHAR(50),
            city VARCHAR(50),
            area VARCHAR(50),
            price INT,
            type VARCHAR(30),
            owner_id INT,
            FOREIGN KEY (owner_id) REFERENCES owners(owner_id)
        )
    """)

    cn.commit()
    print("✅ Database and tables created successfully!")

except ms.Error as err:
    print("❌ Error:", err)

finally:
    if 'cur' in locals():
        cur.close()
    if 'cn' in locals():
        cn.close()
    print("Database connection closed.")
