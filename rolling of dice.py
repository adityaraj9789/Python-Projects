import random
record=[]

while(True):
    choice=input("Enter the 'ROLL'to roll the dice: ")
    if (choice!="roll"):
        break
    n=random.randint(1,6)
    print(n)
    record.append(n)
    print("all results of roll is: ",record)