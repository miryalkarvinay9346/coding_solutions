# cook your dish here
for _ in range(int(input())):
    n=int(input())
    a=[0]*(n+1)
    for k in range(1,n+1):
        for i in range(k,n+1,k):
            a[i-1]=not a[i-1]
        if a[k]==1:
            if k<n:
                a[k+1]=not a[k+1]
    print(a.count(1))
        