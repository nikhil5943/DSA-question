def f(i):
    if i==len(ls)-1:
        print("sorted")
        return
    if ls[i]<=ls[i+1]:
        f(i+1)
    else:
       print("not sorted")
       return
ls=[1,2,5,4,3]
f(0)
    