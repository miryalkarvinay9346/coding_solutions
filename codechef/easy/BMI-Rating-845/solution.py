# cook your dish here
for _ in range(int(input())):
    m,h=map(int,input().split())
    k=m/(h*h)
    if k<=18:
        print(1)
    elif k in range(19,25):
        print(2)
    elif k in range(25,30):
        print(3)
    else:
        print(4)