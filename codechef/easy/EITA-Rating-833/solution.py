# cook your dish here
for _ in range(int(input())):
    d,x,y,z=map(int,input().split())
    a=7*x
    b=d*y+(7-d)*z
    print(max(a,b))