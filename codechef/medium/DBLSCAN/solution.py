# cook your dish here
for _ in range(int(input())):
    n,x=map(int,input().split())
    a=list(map(int,input().split()))
    s=x-sum(a)
    if s<0:
        print("NO")
    else:
        c=0
        for i in a:
            if i==s:
                c+=1
        print("YES" if c==1 else "NO")
    