# cook your dish here
for _ in range(int(input())):
    n,m,k=map(int,input().split())
    a=[]
    for i in range(n):
        a.append(input())
    pa=0
    gain=[0]*m
    for i in a:
        c=i.count("1")
        if c>=k:
            pa+=1
        elif c==k-1:
            for j in range(m):
                if i[j]=="0":
                    gain[j]=gain[j]+1
                    
    print(pa+max(gain))