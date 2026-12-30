'''You are given a string word made of English letters. Its capitals are used correctly when one of these three things is true:

every letter is a capital, as in "UNESCO";
no letter is a capital, as in "river";
only the first letter is a capital, as in "Lisbon".
Return true if the capitals in word are used correctly, and false otherwise.

Example 1
Input: word = "Monday"

Output: true
Explanation: Only the first letter, M, is a capital.

Example 2
Input: word = "GREEn"

Output: false
Explanation: The first four letters are capitals, but the last one is not. So not every letter is a capital, and more than just the first letter is.

Example 3
Input: word = "q"

Output: true
Explanation: A single small letter has no capitals at all, which is allowed.'''

s="Lisbon"
n=len(s)
check=True
if n==1:
    check=True
else:
    if s[0] not in "QWERYUIOPASDFGHJKLZXCVBNM":
        check=False
    for i in range(1,n):
        if s[i] not in "qwertyuiopasdfghjklzxcvbnm":
            check=False
print(check)