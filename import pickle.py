import pickle
print("WORKING WITH BINARY FILES")
bfile=open("Emfile.dat",'wb')
recno=1
print("Enter the records of the Employees")
print()
while True:
    print("Record no.= ",recno)
    eno=int(input("\tEmployee number: "))
    enmae=input("\tEmloyee name: ")
    ebasic=int(input("\tBasic salry: "))
    allow=int(input("\tAllowances: "))
    total=ebasic+allow
    print("\tTOTAL SALARY= ",total)
    edata=[eno,enmae,ebasic,allow,total]
    pickle.dump(edata,bfile)
    ans=input("WANT TO ADD MORE DATA (Y/N): ")
    recno+=1
    if ans.lower()=='n':
        print("\tRECORD ENTRY DONE!!")
        print()
        break
print("Size of the binary file(in bytes): ",bfile.tell())
bfile.close()
print("NOW READING DATA FROM EMPLOYEE FILE")
print()
readrec=1
try:
    with open("Emfile.dat",'rb') as file:
        while True:
            edata=pickle.load(file)
            print(f"RECORD NO.= {readrec}")
            print(edata)
            readrec+=1
except EOFError:
    pass
print("READING OF DATA OVER!!")
bfile.close()
import qrcode as qr
a=qr.make(bfile)
a.save("qrem.png")
print(a)