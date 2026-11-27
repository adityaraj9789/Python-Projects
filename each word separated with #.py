filein=open("Dawn.txt",'w')
line=''
while line:
    line=filein.write("""My name is adityaraj mhaske i study in 12th sci""")
    for w in line:
        if w=='':
            print("#",end="")
        else:
            print(w,end="")
    print(filein)
filein.close()
print(line)
