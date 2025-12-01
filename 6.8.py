n=int(input())
if n==1:
    print(0)
else:
    n-=1
    if n<=9:
        print(n)
    else:
        n-=9
        if n<=90*2:
            nomer=10+(n-1)//2 # определяемся с числом от 10 до 99
            if n%2!=0:
                r=nomer//10 # 1 цифра
            else:
                r=nomer%10 #2 цифра
            print(r)
        else:
            n-=180
            nomer=100+(n-1)//3 #определяемся с числом от 100 до 200
            nomer2=(n-1)%3 # определяем какая по счету цифра в числе нужна
            if nomer2==0:
                r=nomer//100
            elif nomer2==1:
                r=(nomer//10)%10
            else:
                r=nomer%10
            print(r)

