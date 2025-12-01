n,k,m=map(int,input().split())
if 2*n%k==0:
    print((2*n)//k*m)
else:
    print(((2*n)//k+1)*m)

