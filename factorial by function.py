def factorial(n):
    result=1
    for i in range(1,n+1):
        result*=i
    return result
num=int(input('Enter the Number to get the factorial: '))
print('factorial of the number is: ',factorial(num))



