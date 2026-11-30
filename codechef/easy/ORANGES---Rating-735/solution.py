# cook your dish here
T=int(input())
for i in range(T):
    N,K=map(int,input().split())
    if(K>=N*10 and K<=N*12):
        print("Yes")
    else:
        print("No")
    #print('Yes' if k>=n*10 and k<=n*12 else 'No')