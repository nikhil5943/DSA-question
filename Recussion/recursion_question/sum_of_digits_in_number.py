'''n=567
sum=0
while n>0:
    num=n%10
    sum=sum+num
    n=n//10
print(sum)'''
def f(n,sum):
    if n>0:
        sum=sum+ n%10
        f(n//10,sum)
    else:
        print(sum)
        return 
     
f(123,0)
 
    