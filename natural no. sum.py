def natsum(n):
    sum=0
    for i in range(1,n+1):
        sum=sum+i
    return sum
n=int(input("enter the no. of ntural no. to get sum of:-"))
sum1=natsum(n)
print("the sum of natural no. is:-",sum1)
