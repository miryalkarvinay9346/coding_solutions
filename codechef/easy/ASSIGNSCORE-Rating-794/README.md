# ASSIGNSCORE - Rating 794

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Assignment Score

Chef has a total of $N + 1$ assignments. He knows his score on the first $N$ of them, and he is now working on his last assignment. His scores in the first $N$ assignment are $A_1, A_2, ..., A_N$. Each of them are graded out of $100$ marks, and his total marks is just a sum of all his $N + 1$ assignment marks.

Chef is now worried about he might fail in his course. He will fail if he scores less than $50\%$ of the total marks. Can you help Chef find what is the minimum score he needs to get to not fail? It may be impossible for Chef to pass, output $-1$ then.

### Input Format
- The first line of input will contain a single integer $T$, denoting the number of test cases.
- Each test case consists of multiple lines of input.
- The first line contains $N$ - the number of completed assignments
- The second line contains $N$ integers - $A_1, A_2, ...., A_N$ - the scores on those assignments
### Output Format

For each test case, output on a new line

- The minimum score needed on the $N + 1$'th assignment for Chef to pass, if it possible for him to pass
- $-1$ if it is impossible for Chef to pass
### Constraints
- $1 \le T \le 100$
- $1 \le N \le 100$
- $0 \le A_i \le 100$
### Sample 1:
Input
Output
```
4
1
67
2
53 32
3
0 0 0
2
100 100

```
```
33
65
-1
0
```
### Explanation:

 **Test Case 1** : Chef needs atleast $50 \%$, i.e. $0.5 * 200 = 100$ marks to pass. He has $67$ marks, hence he needs $33$ marks more.

 **Test Case 3** : Even if Chef gets $100$, he will only have $25 \%$ marks. Hence, it is impossible for Chef to pass.

## Solution

**Language:** Python  
**Runtime:** 0.01 s  
**Memory:** N/A  
**Submitted:** 2026-12-18T04:10:02.272Z  

```py
# cook your dish here
for _ in range(int(input())):
    n=int(input())
    a=list(map(int,input().split()))
    s=sum(a)
    ans=-1
    for i in range(0,101):
        if((s+i)>=50*(n+1)):
            ans=i
            break
    print(ans)
```

---

[View on CodeChef](https://www.codechef.com/problems/ASSIGNSCORE)