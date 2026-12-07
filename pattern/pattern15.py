'''
ABCDE
ABCD
ABC
AB
A
'''
n=5
for i in range(n,0,-1):
    x=65
    for j in range(1,i+1):
        print(chr(x),end="")
        x=x+1
    print()