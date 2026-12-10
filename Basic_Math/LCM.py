x=6
y=4
if x>y:
    greater=x
else :
    greater=y
while True:
    if greater%x==0 and greater%y==0 :
        lcm=greater
        break
    greater+=1
print(greater)