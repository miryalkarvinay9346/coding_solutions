# cook your dish here
import math
T=int(input())
for i in range(T):
    A,B=map(int,input().split())
    total=0
    while A!=B:
        if(A>B):
            c=math.ceil(A/2)
            A=A-c
        else:
            c=math.ceil(B/2)
            B=B-c
        total=total+c
    print(total)