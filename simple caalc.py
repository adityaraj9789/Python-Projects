def add(a,b):
    print(a+b)
def sub(a,b):
    print(a-b)
def mult(a,b):
    print( a*b)
while True:
    a=float(input("enter the number 1: "))
    b=float(input("enter the number 2: "))
    ch=input("Enter your operation (+ , - , *)")
    if ch=='+':
        x=print(add(a,b))
    elif ch=='-':
       y=print(sub(a,b))
    elif ch=='*':
      z=print(mult(a,b))
    
    with open("Calculation.txt",'w') as file:
        file.write(x,z)
    
    ad=input("want to do more calculation more(y/n)")
    if ad.lower()=='n':
        break
    elif ad.lower()=='y':
        continue
    else:
        print("enter the given option only")
        break


    
    
    

print("the calculation is over")


