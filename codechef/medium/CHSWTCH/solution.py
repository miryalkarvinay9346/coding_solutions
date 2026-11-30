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
    cur=1
    p=1
    c=set(c)
    for k in a:
        if k in c:
            p=2
        else:
            p=1
        if p!=cur:
            s+=1
            cur=p
    print(s)
            