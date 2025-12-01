a,b=map(int,input().split('x'))
c,d,e=map(int,input().split('x'))
mn=min(a,b)
mx=max(a,b)
min1=min(c,d,e)
if min1==c :
    min2=min(d,e)
elif min1==d :
    min2=min(c,e)
else:
    min2=min(c,d)
if min1<=mn and min2<=mx:
    print('yes')
else:
    print('no')
