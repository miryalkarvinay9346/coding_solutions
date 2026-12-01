# cook your dish here
for _ in range(int(input())):
    donut_types,customers_count=map(int,input().split())
    donuts_available=list(map(int,input().split()))
    customer_requests=list(map(int, input().split()))
    sad_customers=0
    for request in customer_requests:
        donut_type=request-1
        if donuts_available[donut_type]>0:
            donuts_available[donut_type]-=1
        else:
            sad_customers+=1
    print(sad_customers)
