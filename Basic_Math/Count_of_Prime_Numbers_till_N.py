n=10

count=0
for i in range(1,n+1):
    check=0
    for j in range(1,i+1):
        if i%j==0:
            check+=1
         
    if check==2:
        print(i,end=" ")
        count+=1
print(f"count : {count}")
        