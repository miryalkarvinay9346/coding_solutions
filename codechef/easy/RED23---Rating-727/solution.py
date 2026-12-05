# cook your dish here
for i in range(int(input())):
    n=int(input())
    while True:
        if n==3:
            print(n)
            break
        elif n%2==0:
            n//=2
        elif n>3:
            n-=3
        else:
            print(n)
            break