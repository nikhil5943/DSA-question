n=7
check=0
for i in range(1,n+1):
    if n%i == 0:
        check+=1

if check ==2:
    print("prime")
else:
    print("not prime")
    