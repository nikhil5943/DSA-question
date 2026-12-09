'''

 
You are given an integer n. Return the integer formed by placing the digits of n in reverse order.

'''
n=12345
while n>0:
    num=n%10
    print(num,end="")
    n=n//10

    