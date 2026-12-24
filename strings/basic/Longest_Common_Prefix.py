s=["abcfg","abghi","abci","abckj"]
s.sort()
print(s)
first=s[0]
last=s[-1]
prefix=""
i=0
while True:
    if first[i]==last[i]:
        prefix+=first[i]
        i+=1
    else:
        break
print(prefix)