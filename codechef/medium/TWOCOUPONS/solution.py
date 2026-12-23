# cook your dish here
x,y=map(int,input().split())
print(min(x-x//10-y,(x-y)-(x-y)//10))