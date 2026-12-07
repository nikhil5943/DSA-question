'''
1        1
12      21
123    321
1234  4321
1234554321
  '''
n=5
k=n*2-2
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end="")

    print(" "*k,end="")
    if(k!=0):
        k=k-2

    for j in range(i,0,-1):
        print(j,end="")
    print()
    '''time complicity o(n^2)
       space complicity o(n) '''
