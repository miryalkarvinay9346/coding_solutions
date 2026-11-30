# cook your dish here
s=input()
c=0
for i in s:
    if i not in "AEIOU":
        c+=1
f=1
for i in range(2,c+1):
    f=f*i
print(f)