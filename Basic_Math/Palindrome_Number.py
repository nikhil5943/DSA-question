'''
Palindrome Number
'''
x=121
n=x

rev=0
while n>0:
    num=n%10
    rev=rev*10+num
    n=n//10
if x==rev:
    print("Palindrome Number")
else:
    print("not Palindrome Number")