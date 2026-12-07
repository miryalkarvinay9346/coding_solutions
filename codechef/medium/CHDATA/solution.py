# cook your dish here
f,c,g=map(int,input().split())
if f<c*g:
    print("A")
elif f==c*g:
    print("EQUAL")
else:
    print("B")