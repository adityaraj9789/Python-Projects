import pickle


def write():
    f=open("Student_data.dat",'wb')
    record=[]
    while True:
        rno=int(input("enter the roll no.: "))
        name=input("Enter the name: ")
        marks=int(input("Enter the marks:"))
        d=[rno,name,marks]
        record.append(d)
        ch=input("want to add more data(Y/N): ")
        if ch.lower()=='n':
            break
    pickle.dump(record,f)
    print("Record Written Succesfully")
    f.close()
def search():
    f=open("Student_data.dat",'rb')
    s=pickle.load(f)
    rno=int(input("Enter the roll no. to search: "))
    found=0
    for i in s:
        if i[0]==rno:
            print("record found succesfully")
            print(i)
            found=(1)
        if found==0:
            print("record not found please try aagain!!!!")
def read():
    print('LIST OF STUDENTS DETAILS')
    print("**********************************************")
    f=open("Student_data.dat",'rb')
    s=pickle.load(f)

    for i in s:
        print(i)
y=True
while(y==True):
    print("""Enter the choice no.:
          1:Insert
          2:Search
          3:Read
          4:Exit""")
    x=int(input())
    if x==1:
        write()
    elif x==2:
        search()
    elif x==3:
        read()
    elif x==4:
        break
    else:
        print("Invalid Input!!!!")
    