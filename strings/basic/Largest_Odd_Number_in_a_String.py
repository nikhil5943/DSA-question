s="13456"
for i in range(len(s)-1,-1,-1):
     if int(s[i])%2 ==1:
          print(s[:i+1])
          break    
    