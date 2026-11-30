# cook your dish here
x,p,m=map(int,input().split())
if x<5:
    if x*p>=m:
        print("YES")
    else:
        print("NO")
else:
    k=(x-1)*p
    if k>=m:
        print("YES")
    else:
        print("NO")
    
    