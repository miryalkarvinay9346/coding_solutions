# cook your dish here
for _ in range(int(input())):
    n=int(input())
    s=input()
    c=0
    for i in range(n):
        if s[i]=="1":
            if i>0 and s[i-1]=="1":
                c+=2
            else:
                c+=1
    print(c)