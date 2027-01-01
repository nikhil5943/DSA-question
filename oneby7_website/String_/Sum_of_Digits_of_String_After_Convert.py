'''


You are given a string s of lowercase English letters and an integer k.

First, replace every letter with its position in the alphabet, where a is 1, b is 2 and so on up to z, which is 26. Write these numbers one after another to get one long string of digits. For example, "cat" becomes "3120".

Then do k rounds. In each round, replace the current number with the sum of its digits. The first round works on the string of digits itself. Return the number left after the last round.

Example 1
Input: s = "joy", k = 2

Output: 5
Explanation: j, o and y are 10, 15 and 25, so the digits are 101525. Round 1 gives 1 + 0 + 1 + 5 + 2 + 5 = 14, and round 2 gives 1 + 4 = 5.

Example 2
Input: s = "zebra", k = 1

Output: 25
Explanation: The digits are 2652181, and 2 + 6 + 5 + 2 + 1 + 8 + 1 = 25. With one round, the answer can still have two digits.

Example 3
Input: s = "sky", k = 1000000000

Output: 1
Explanation: The digits are 191125. The rounds give 19, then 10, then 1, and every later round turns 1 into 1 again.'''
 
s="nikhil"
k=2
n=""

sum=0
result=0
for i in s:
    n+=str(ord(i)-96)
n=int(n)
print("cat :",n)
for i in range(k):
    if i==k:
        print("add is done")
        break
    else:
        
        while n!=0:
            num=n%10
            sum+=num
            n//=10
    n=sum
    sum=0
    
print(n)
    


