def f(n):
    if n==1:
        print(1)
        return
    print(n)
    f(n-1)
f(5)