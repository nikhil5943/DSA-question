'''
*********
 *******
  *****
   ***
    *
    '''
n=5
for i in range(n+1):
            space=" "*(i)
# or you can use (2n-(2i+1))
            star="*"*(n*2+1)
            n=n-1
            print(space+star+space)