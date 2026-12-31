# ODDSEVENS - Rating 872

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Odds and Evens

Alice and Bob play the classic game of odds and evens. In this game, each of the two players choose a number between $1$ and $5$ without revealing to their opponent. Both of the players then simultaneously reveal their number by holding up that many fingers of their hand. Then the winner is decided based upon whether the sum of numbers played by both the players is odd or even. In this game we assume that if the sum is odd then Alice wins, otherwise Bob wins.

If Alice held up $a$ fingers and Bob held up $b$ fingers, determine who won the game.

### Input Format
- First line will contain $T$, number of testcases. Then the $T$ testcases follow.
- Each testcase contains of a single line of input, two integers $a, b$ which denote the number played by Alice and Bob respectively.
### Output Format

For each testcase, output which player won the game.

### Constraints
- $1 \leq T \leq 1000$
- $1 \leq a, b \leq 5$
### Sample 1:
Input
Output
```
2
1 1
1 2

```
```
Bob
Alice

```
### Explanation:

In the first test case, Alice and Bob both played $1$. The sum of the numbers played by them is $2$ which is even. Therefore Bob wins.

In the second test case, Alice played $1$ while Bob played $2$. The sum of the numbers played by them is $3$ which is odd. Therefore Alice wins.

## Solution

**Language:** Python  
**Runtime:** 0.01 s  
**Memory:** N/A  
**Submitted:** 2026-12-31T18:35:27.450Z  

```py
# cook your dish here
for _ in range(int(input())):
    a,b=map(int,input().split())
    if (a+b)%2==0:
        print("Bob")
    else:
        print("Alice")
```

---

[View on CodeChef](https://www.codechef.com/problems/ODDSEVENS)