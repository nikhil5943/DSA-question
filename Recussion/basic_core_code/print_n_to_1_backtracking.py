def f(i,n):
    if i==n+1:
        return
    f(i+1,n)
    print(i)
f(1,4)