# cook your dish here
for _ in range(int(input())):
    n=int(input())
    a=list(map(int,input().split()))
    c=float('inf')
    for i in range(n-1):
        c=min(c,a[i]+a[i+1]//2)
    a.sort()
    k=a[0]+a[1]
    print(min(k,c))