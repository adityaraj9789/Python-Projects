try:
    a=float(input("enter the no. 1: "))
    b=float(input("enter the no. 2: "))
    c=a/b
except ZeroDivisionError:
    print("the value of 2nd no. cant be zero")
except ValueError:
    print("the value should always in Integers")
else:
    print("The quotient of two no. is:",c)
finally:
    print("OVER AND OUT")
    