k=int(input())
n=0
for a in range(k//5+1):
    if  (k-5*a)%7==0:
        n+=1
if n>0:
    print('yes')
else:
    print('no')