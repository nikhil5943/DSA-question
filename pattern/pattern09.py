'''
    * 
   ***
  *****
 *******
*********
*********
 *******
  *****
   ***
    *'''
n=5
for i in range(n):
    space=" "*(n-i-1)
    star="*"*(i*2+1)
    print(space+star)
    if(i==n-1):
      for i in range(n):
         space=" "*i
         star="*"*(2*n-(2*i+1))
         print(space+star)