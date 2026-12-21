# cook your dish here
for _ in range(int(input())):
    n=int(input())
    a=list(map(int,input().split()))
    b=list(map(int,input().split()))
    a_max,b_max,k,m=0,0,0,0
    for i in range(n):
        if a[i]>0:
            k+=1
            a_max=max(a_max,k)
        else:
            k=0
        if b[i]>0:
            m+=1
            b_max=max(b_max,m)
        else:
            m=0
    if a_max>b_max:
        print("TARA")
    elif a_max==b_max:
        print("DRAW")
    else:
        print("NEEL")