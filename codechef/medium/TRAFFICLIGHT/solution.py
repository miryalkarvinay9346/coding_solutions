# cook your dish here
g,r,t=map(int,input().split())
if (t%(g+r))<g:
    print("GREEN")
else:
    print("RED")