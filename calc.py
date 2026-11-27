def add(a,b):
    c=a+b
    print("The sum is = ",c)
    return c
def sub(a,b):
    c=a-b
    print("The diffrence is= ",c)
    return c
def mul(a,b):
    c=a*b
    print("The multiplication is= ",c)
    return c
def div(a,b):
    c=a/b
    print("The division is= ",c)
    return c
a=float(input("Enter the value of A: "))
b=float(input("Enter the value of B: "))
o=input('''Choose the operation to work on 
        1)+
        2)-
        3)X
        4)/
        Enter: ''')
if o=="+":
    add(a,b)
elif  o=="-":
    sub(a,b)
elif o=="X":
    mul(a,b)
else:
    div(a,b)
print('''simple calculation success.....
      next for the All calculator....
      trigo table''')
