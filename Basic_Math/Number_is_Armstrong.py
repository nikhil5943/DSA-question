n=153
temp=n
arm=0
while temp>0:
    num=temp%10
    arm=arm+num**3
    temp=temp//10
if arm == n:
    print("Number is Armstrong")
else:
    print("not Number is Armstrong")