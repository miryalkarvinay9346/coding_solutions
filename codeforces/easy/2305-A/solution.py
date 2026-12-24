for _ in range(int(input())):
    a,d,l,r,k=map(int,input().split())
    t=a
    for i in range(k):
        if l<= t and t<=r:
            t=r+1
        if i==k-1:
            print(t)
        else:
            t+=d