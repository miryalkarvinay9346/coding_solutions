# cook your dish here
for _ in range(int(input())):
    n,d=map(int,input().split())
    a=list(map(int,input().split()))
    c=0
    curr='close'
    for i in range(n):
        if curr=='close':
            if a[i]>d:
                c+=1
                curr='long'
        else:#curr='long'
            if a[i]<=d:
                c+=1
                curr='close'
    print(c)