'''s="nikhil"
n=len(s)
for i in range(n):
    print(s[n-i-1],end='')'''
def rev(i):
    if i == len(s):
        return
    print(s[(len(s)-i-1)],end='')
    rev(i+1)
s="nikhil"
rev(0)

