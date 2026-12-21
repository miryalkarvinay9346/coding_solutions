# cook your dish here
x,y,t,d=map(int,input().split())
if x*t>=(y*t)+d:
    print("YES")
else:
    print("NO")