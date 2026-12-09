# cook your dish here
for _ in range(int(input())):
    n=int(input())
    a=list(map(int,input().split()))
    t=0
    c=100*100
    for i in a:
        c=min(c,i)
        t+=c
    print(t)