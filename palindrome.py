def palindrome (n):
    original=n
    reverse=0
    while n>0:
        digit=n%10
        reverse= reverse*10+digit
        n=n//10
    return original==reverse
n=int(input('Enter the number to check palindrome: '))
if palindrome(n):
    print(n,'the number is palindrome...')
    print('the reverse was',palindrome(n))
else:
    print("the number is not palindrome...")

