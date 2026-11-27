def isempty(stk):
    if stk==[]:
        return True
    else:
        return False
def add(stk,item):
    stk.append(item)
    top=len(stk)-1
def remove(stk):
    if stk==[]:
        print('STACK EMPTY: UNDERFLOW')
    else:
        print('DELETED STUDENT IS: ',stk.pop())
def display(stk):
    if isempty(stk):
        print('STACK IS EMPTY')
    else:
        top=len(stk)-1
        print(stk[top],'-top')
        for a in range(top-1,-1,-1):
            print(stk[a])
stack=[]
top=None
while True:
    print('STACK OPERATIONS')
    print('1.ADD STUDENT')
    print('2.DISPLAY STACK')
    print('3.REMOVE STUDENT')
    print('4.EXIT')
    ch=int(input('ENTER YOUR CHOICE(1-4): '))
    if ch==1:
        rno=int(input('Enter the roll no.: '))
        sname=input('Enter the name of Student: ')
        item=[rno,sname]
        add(stack,item)
        
    elif ch==2:
        display(stack)
        
    elif ch==3:
        remove(stack)
        
    elif ch==4:
        break
    else:
        print('INAVALID CHOICE CHOOSE THE CORRECT OPERATION')
        
    