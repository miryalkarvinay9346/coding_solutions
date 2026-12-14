# cook your dish here
n=int(input())
s=input()
c=0
for i in s:
    if i in "aeiou":
        c+=1
print(c)