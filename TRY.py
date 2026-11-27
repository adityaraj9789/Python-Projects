a=float(input("the values of first item:"))
b=float(input("the value of second item:"))
try:
    c=a/b
    print('the division is ',c)

except ZeroDivisionError:
        print('the value of second item should be not zero')
