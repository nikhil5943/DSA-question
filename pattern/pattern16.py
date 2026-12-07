'''
A
BB
CCC
DDDD
EEEEE

'''
'''n=5
x=64
for i in range(n):
    x=x+1
    for j in range(i+1):
        print(chr(x),end="")
    
    print()'''
n=5
x=65
for i in range(1,n+1):
    row=chr(x)*i
    print(row)
    x=x+1