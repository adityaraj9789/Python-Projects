def is_prime(n):
    if n<=1:
        return False
    for i in range (2,int(n**0.5)+1):
        if n%i==0:
            return False
    return True
num=int(input('Enter the number to check prime: '))
if is_prime(num):
    print(num,'the number is prime ')
else:
    print(num,'the number is composite')
    