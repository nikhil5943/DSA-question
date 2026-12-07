'''
1 
2 3 
4 5 6 
7 8 9 10 
11 12 13 14 15 
'''
n=5
count=1
for i in range(n+1):
    for j in range(i):
        print(count,end=" ")
        count=count+1
    print()
    ''' 
      time complicity o(n^2)
      space complicity o(1)
      '''