import random
import string
def password():
    length=5
    char= string.ascii_letters + string.digits
    password1=''.join(random.choice(char)for _ in range(length))
    return password1
a=int(input("Enter the no. of password you want: "))
passwords=[]
for i in range(0,a):
    pass_gen=(password())
    print(f"Password{i+1}:{pass_gen}")
    passwords.append(f"Passwords{i+1}:{pass_gen}")
with open("Generated.doc",'w') as file:
    file.writelines(str(passwords))
print("Password saved in file....!")