def rev(i):
   if i>=n//2:
     
     return True
     
        
   if ls[i]!=ls[n-i-1] :
    
    return False
   return rev(i+1)
   
   
ls="abbab"
n=len(ls)
if rev(0):
  print("pal")
else:
  print("npal")

