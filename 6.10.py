x1,y1,x2,y2 = map(float,input().split())
x3,y3,x4,y4 = map(float,input().split())
if x2<x3 or x4<x1 or y2>y3 or y4>y1:
    print('прямоугольники лежат вне друг друга, не касаясь')
elif x2==x3 or x4==x1 or y2==y3 or y4==y1:
    print('прямугольники имеют касание')
elif x1>=x3 and x2<=x4 and y1<=y3 and y2>y4:
    print('один прямоугольник лежить внтури  другого, не касасясь')
elif x3>=x1 and x4<=x2 and y3<=y1 and y4>y2:
    print('один прямоугольник лежит внтури другого, не касасясь')
else:
    print('прямоугольники имеют пересечение')