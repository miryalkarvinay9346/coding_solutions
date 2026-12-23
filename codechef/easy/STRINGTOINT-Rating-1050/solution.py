def myAtoi(s: str) -> int:
    #write your code here...
    k=0
    if not s:
        return 0
    sign=1
    i=0
    # Check sign
    if i<len(s) and s[i]=='-':
        sign=-1
        i+=1
    elif i<len(s) and s[i]=='+':
        i+=1
        
    while i<len(s) and s[i].isdigit():
        k=k*10+int(s[i])
        i+=1
    k = k*sign
    # Clamp range
    k = max(-2147483648, min(k, 2147483647))
    return k
