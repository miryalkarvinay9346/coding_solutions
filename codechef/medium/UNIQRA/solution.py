# cook your dish here
for _ in range(int(input())):
    n=int(input())
    a=list(map(int,input().split()))
    a.sort()
    c=1
    for i in range(n):
        if a[i]>i+1:
            c=0
            break
    print("YES" if c else "NO")