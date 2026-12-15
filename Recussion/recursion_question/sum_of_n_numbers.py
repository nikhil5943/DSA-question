'''def f(i,n,sum):
    if i==n:
        print(sum)
        return
    sum+=i
    f(i+1,n,sum)
     
    
f(0,3,0)
'''


'''def f(i,sum):
    if(i<1):
        print(sum)
        return
    f(i-1,sum+i)
f(10,0)'''


'''
functional recussion 
'''
def f(n):
    if(n==0):
        return 0
    return n+f(n-1)
print(f(10))