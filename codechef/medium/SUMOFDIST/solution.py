# cook your dish here
for _ in range(int(input())):
    a,b,d=map(int,input().split())
    if abs(a-b)>d:
        print(0)
    elif d==abs(a-b):
        print(abs(a-b)+1)
    else:
        if (d-(abs(a-b)))%2==1:
            print(0)
        else:
            print(2)