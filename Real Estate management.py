import mysql.connector as ms 

print("""
====================================
  Real Estate Property Management
====================================
""")

# Step 1: Connect to MySQL
pd = input("Enter MySQL password: ")

cn = ms.connect(host="localhost", user="adityaraj", password='9789')
cur = cn.cursor()
print("✅ Connected to MySQL successfully!")

# Step 2: Create database
cur.execute("CREATE DATABASE IF NOT EXISTS real_estate_db")
cur.execute("USE real_estate_db")

# Step 3: Create table
cur.execute("""
    CREATE TABLE IF NOT EXISTS properties (
        pid INT PRIMARY KEY,
        name VARCHAR(50),
        city VARCHAR(50),
        area VARCHAR(50),
        price INT,
        type VARCHAR(30)
    )
""")

cn.commit()
print("✅ Database and table created successfully!")

# Step 4: Close connection
cur.close()
cn.close()
print("Database setup complete.")
