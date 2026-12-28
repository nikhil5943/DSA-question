
s="nik"
ls=[]
for i in s:
    ls.append(i)
for i in range(len(ls)//2):
    ls[i],ls[len(s)-1-i]=ls[len(s)-1-i],ls[i]
print("".join(ls))
  
