a=list()
i=list()
for i in range(1,5):
    i=input("enter the value")
    a.append(i)
def listlen(a):
    if len(a)==5:
        print('the list is full ')
    else:
        print('the list is not full')
listlen(a)
