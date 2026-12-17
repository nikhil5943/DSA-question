'''def reverse_array(arr):
    left = 0
    right = len(arr) - 1

    while left < right:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1

    return arr

# Example
nums = [1, 2, 3, 4, 5]
print(reverse_array(nums))  # Output: [5, 4, 3, 2, 1]'''


'''a=1
b=2
a,b=b,a
print(a,b)
'''

'''ls=[1,2,3,4]
a=0
b=len(ls)-1
for i in range(len(ls)//2):
   ls[a],ls[b]=ls[b],ls[a]
   a+=1
   b-=1
print(ls)'''

''' 
$O(n)$ time complexity and $O(n)$ space complexity.'''
'''
using two pointers 
def rev(start,end):
    if start>end:
        
        return
    ls[start],ls[end]=ls[end],ls[start]
    rev(start+1,end-1)
ls=[1,2,3,4,5]
rev(0,len(ls)-1,)
print(ls)'''




#using single pointer 
def rev(i):
    if i >= n//2 :
        return
    ls[i],ls[n-i-1]=ls[n-i-1],ls[i]
    rev(i+1)
ls=[1,2,3,4,5]
n=len(ls)
rev(0)
print(ls)



