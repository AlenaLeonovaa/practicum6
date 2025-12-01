import math
x1,y1,r1 = map(float,input().split())
x2,y2,r2 = map(float,input().split())
d = ((x2-x1)**2 + (y2-y1)**2)**(1/2)
if d > r1 + r2:
    print('окружности лежат одна вне другой, не касаясь')
elif d == (r1+r2):
    print('окружности имеют внешнее касание')
elif d > abs(r1-r2) and d < (r1+r2):
    print('окружности пересекаются')
elif d==abs(r1-r2):
    print('окружности имеют внутреннее касание')
else:
    print('одна окружность лежит внутри другой, не касаясь')