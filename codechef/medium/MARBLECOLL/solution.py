# cook your dish here
for _ in range(int(input())):
    n=int(input())
    a=list(map(int,input().split()))
    l=2*(min(a))
    t=0
    c=0
    for i in a:
        if i<l:
            t+=i
        else:
            c+=1
    t+=c*l
    print(t)