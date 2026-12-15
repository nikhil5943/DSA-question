def f(n):
    if n==0:
        return 1
    return n*f(n-1)

print(f(5))


def f2(i,mul):
    if i==1:
     print(mul)
     return
    mul*=i
    f2(i-1,mul)
f2(5,1)

    
    