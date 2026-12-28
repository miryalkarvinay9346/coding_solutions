# cook your dish here
n=int(input())
a=list(map(int,input().split()))
s=0
f={}
l={}
for i in range(n):
    if a[i] not in f:
        f[a[i]]=i
    l[a[i]]=i
for i in f:
    s+=abs(f[i]-l[i])
print(s)