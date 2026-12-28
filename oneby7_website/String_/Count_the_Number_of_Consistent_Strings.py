'''Example 1
Input:
allowed = "cat"
words = ["act",
         "tact",
         "cats",
         "a",
         "taco",
         "attack"]

Output: 3
Explanation: act, tact and a use only c, a and t, so 3 words are consistent. cats has an s, taco has an o, and attack has a k.

Example 2
Input:
allowed = "o"
words = ["o", "oo", "ooo", "on", "no"]

Output: 3
Explanation: Only the letter o is allowed. The first three words hold nothing else, but on and no each hold an n.

Example 3
Input:
allowed = "abcdefghijklmnopqrstuvwxyz"
words = ["quiz", "jumpy", "fox"]

Output: 3
Explanation: Every letter is allowed, so every word is consistent.'''

allowed="cat"
words = ["act",
         "tact",
         "cats",
         "a",
         "taco",
         "attack"]
count=0
 
for i in words:
    check=True
    for j in i:
        if j not in allowed:
            check=False
    if check == True:
        count+=1
            
        
            
print(count)
