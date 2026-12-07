'''
    A
   ABA
  ABCBA
 ABCDCBA
ABCDEDCBA

'''
n=5

for i in range(n):
    
    space=" "*(n-i-1)
    print(space,end="")
    x='A'
    for j in range(2*i+1):
        print(x,end="")
        if j >= i:
            
            
           x=chr(ord(x)-1)
        else:
            
            
           x=chr(ord(x)+1)
      
    print()
    

         
    
