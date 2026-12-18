# cook your dish here
for _ in range(int(input())):
    n=int(input())
    a=list(map(int,input().split()))
    s=sum(a)
    ans=-1
    for i in range(0,101):
        if((s+i)>=50*(n+1)):
            ans=i
            break
    print(ans)