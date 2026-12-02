# cook your dish here
for _ in range(int(input())):
    n=input()
    a=[0]*n
    for k in range(1,n):
        for i in range(k,n,k):
            a[i-1]=not a[i-1]
        if a[k-1]==1:
            if k+1<=n:
                a[]
        