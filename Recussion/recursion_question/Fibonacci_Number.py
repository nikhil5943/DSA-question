'''n=5
a=0
b=1
print(a,b,end=" ")

for i in range(n):
    
    c=a+b
    print(c,end=" ")
    a=b
    b=c'''
def fib(n):
    # Base cases
    if n <= 1:
        return n
    # Recursive step
    return fib(n - 1) + fib(n - 2)

print(fib(6))  # Output: 8
