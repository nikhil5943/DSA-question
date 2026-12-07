'''  
    *
   ***
  *****
 *******
*********
'''
'''method-1 
n=5
for i in range(n):
    for j in range(n-i-1):
        print(" ",end="")
    for k in range(i*2+1):
        print("*",end="")
    for j in range(n-i-1):
        print(" ",end="")
    print()'''

class solution:
    def pattern7(self,n)->None:
        for i in range(n):
            space=" "*(n-i-1)
            star="*"*(i*2+1)
            print(space+star+space)

if __name__=="__main__":
    sol= solution()
    sol.pattern7(5)