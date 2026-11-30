# cook your dish here
for _ in range(int(input())):
    n,m=map(int,input().split())
    f=list(map(int,input().split()))
    c=list(map(int,input().split()))
    s=0
    a=f
    for i in c:
        a.append(i)
    a.sort()
    print(a)