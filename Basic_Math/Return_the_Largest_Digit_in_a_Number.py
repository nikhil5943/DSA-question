'''You are given an integer n. Return the largest digit present in the number.
'''
n=12345678
large=0
while n>0:
    num=n%10
    if num>large:
        large=num
    n=n//10
print(f" the Largest Digit in a Number:{large}")
