# GEVILY19

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

### Pen Switch

A teacher writes $N$ numbers $A_1, A_2, \ldots, A_N$ on a whiteboard, in this order. She writes each odd number with a green pen and each even number with a red pen.

A switch from green to red happens when she writes an odd number and the next number she writes is even. Switches from red to green are not counted, and picking up the first pen is not a switch.

Find the number of switches from green to red.

### Input Format
- The first line contains an integer $N$, the number of integers.
- The second line contains $N$ space-separated integers $A_1, A_2, \ldots, A_N$.
### Output Format

Print a single integer: the number of switches from green to red.

### Constraints
- $1 \le N \le 10^5$
- $1 \le A_i \le 10^9$
### Sample 1:
Input
Output

```
5
1 2 3 4 5
```

```
2
```

### Explanation:

The colors are green, red, green, red, green. The green-to-red switches happen from $1$ to $2$ and from $3$ to $4$.

### Sample 2:
Input
Output

```
7
3 5 2 4 6 1 8
```

```
2
```

### Explanation:

The colors are green, green, red, red, red, green, red. The green-to-red switches happen from $5$ to $2$ and from $1$ to $8$.

### Sample 3:
Input
Output

```
4
2 4 6 8
```

```
0
```

### Explanation:

Every number is written in red, so there are no switches.

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-07T13:37:11.234Z  

```py
# cook your dish here
n=int(input())
a=list(map(int,input().split()))
c=0
for i in range(n-1):
    if a[i]%2!=0 and a[i+1]%2==0:
        c+=1
print(c)
```

---

[View on CodeChef](https://www.codechef.com/problems/GEVILY19)