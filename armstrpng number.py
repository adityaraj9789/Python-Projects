def armstrong(n):
    num_str=str(n)
    power=len(num_str)
    total=0
    for digit in num_str:
        total+=int(digit)**power
    return total==n
n=int(input('enter a number: '))
if armstrong(n):
    print('the number is armstrong.....')
else:
    print('the number is not armstrong')
    