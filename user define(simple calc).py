def calc(a,b):
    add=a+b
    sub=a-b
    mult=a*b
    div=a/b
    return (add,sub,mult,div)
a=int(input("Enter the 1st no.: "))
b=int(input("Enter the 2nd no."))
op=input("Choose your operation: 1)add /n 2)sub /n 3)multipy /n 4)div")
if op=="add":
    calc(a,b)
    print("the sum is : ",calc(add))
elif op=="sub":
    calc(a,b)
    print("the subtraction is : ",calc(sub))
elif op=="multiply":
    calc(a,b)
    print("the product is : ",calc(mult))
else:
    calc(ab)
    print("the division is :",calc(div))
