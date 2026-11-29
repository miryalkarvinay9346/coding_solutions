T= int(input())
N=0
while N<T:
    X= int(input())
    A= X*(0.2)
    n= 100/A
    z= round(n)
    if z<n:
        print(int(z+1))
    else:
        print(int(z))
    N+=1