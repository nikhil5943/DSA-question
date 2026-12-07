'''
1 
0 1 
1 0 1 
0 1 0 1 
1 0 1 0 1
'''
n=5
count=1
for i in range(n):
    for j in range(i+1):
        print(count,end="")
        if count==1:
          count=0
        else:
          count=1
    print()
 