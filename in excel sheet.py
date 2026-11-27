import random
import string
def password():
    length=5
    char= string.ascii_letters + string.digits
    password1=''.join(random.choice(char)for _ in range(length))
    return password1
a=int(input("Enter the no. of password you want: "))
with open ("Password.doc1",'w') as file:
    file.write(password())
    file.close
print("done")