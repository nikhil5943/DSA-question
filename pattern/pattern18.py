'''
E 
D E 
C D E 
B C D E 
A B C D E
'''
n=5
for i in range(1,n+1):
    x=chr(ord('A')+(n-1)-(i-1))
    for j in range(i):
        print(x,end=" ")
        x=chr(ord(x)+1)
    print()    