'''You are given an integer n. You need to return the number of odd digits present in the number.

The number will have no leading zeroes, except when the number is 0 itself.'''
n=3579
count=0
while n>0:
    num=n % 10
    if num % 2 != 0:
        count=count+1
    n=n//10
print(count)