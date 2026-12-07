'''
**********
****  ****
***    ***
**      **
*        *
*        *
**      **
***    ***
****  ****
**********

'''
"""n=5
for i in range(n,0,-1):
    star="*"*i
    space=" "*
    """
n=5
for i in range(n):
    space=" "*(2*i)
    star="*"*(n-i)
    print(star+space+star)

for i in range(n-1,-1,-1):
    space=" "*(2*i)
    star="*"*(n-i)
    print(star+space+star)
