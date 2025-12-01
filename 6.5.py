c=input()
a=abs(ord(c[0])-ord(c[3]))
b=abs(int(c[1])-int(c[4]))
if [a,b]==[1,2] or [a,b]==[2,1]:
    print("YES")
else:
    print("NO")
