def isempty(stk):
    if stk==[]:
        return True
    else:
        return False
def push(stk,item):
    stk.append(item)
    top=len(stk)-1
def pop(stk):
    if stk==[]:
        print('STACK IS EMPTY: UNDERFLOW')
    else:
        print('DELETED CITY IS: ',stk.pop())
stack=[]
top=None
while True:
    print('STACK OPERATIONS')
    print('1.ADD CITY')
    print('2.REMOVE CITY')
    print('3.EXIT')
    ch=int(input('ENTER THE CHOICE (1-3): '))
    if ch==1:
        pin=int(input('Enter the PINCODE: '))
        cname=input('Enter the city name: ')
        item=[pin,cname]
        push(stack,item)
    elif ch==2:
        pop(stack)
    elif ch==3:
        break
    else:
        print('INVALID CHOICE MADE CHOOSE THE CORRECT')
    
