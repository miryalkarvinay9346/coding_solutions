# cook your dish here
for _ in range(int(input())):
    n=int(input())
    s=input()
    c=0
    for i in range(n-1):
        k=0
        if s[i]==s[i+1]:
            k+=1
            if k==3:
                c+=1
                #k=0
        else:
            k=0
    print(c)
            
            