import csv
from datetime import datetime
def add_expenses(amount,category,note=""):
    date=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("new expense.csv",mode='a',newline="") as file:
        writer=csv.writer(file)
        writer.writerow([date,category,amount,note])
    print("Expense added ")
def veiw_expenses():
    try:
        with open('new expense.csv',mode='r') as file:
            reader=csv.reader(file)
            for row in reader :
                print(row)
    except FileNotFoundError:
        print("No expenses found yet")
while True:
    print('\n >>>>>>>>>>Expense Tracker<<<<<<<<<<<<')
    print('1.Add Expense')
    print('2.View expenses')
    print('3.exit')
    ch=input('choose an option')
    if ch=='1':
        amount=float(input("Enter the amount: "))
        category=input("Enter category (Food,travel,Etc):")
        note=input("Enter note(optional):")
        add_expenses(amount,category,note)
    elif ch=='2':
        veiw_expenses()
    elif ch=='3':
        break
    else:
        print("inavalid choice")
        