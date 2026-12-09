'''You are given an integer n. You need to return the number of digits in the number.

The number will have no leading zeroes, except when the number is 0 itself.'''

n=0

count=0
while n>0:
   num=n%10
   count=count+1
   n=int(n//10)

    
   
print(f"number of digits :{count}")
 