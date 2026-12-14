# Count of Matches in Tournament

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

You are given an integer `n`, the number of teams in a tournament that has strange rules:

- If the current number of teams is even, each team gets paired with another team. A total of n / 2 matches are played, and n / 2 teams advance to the next round.
- If the current number of teams is odd, one team randomly advances in the tournament, and the rest gets paired. A total of (n - 1) / 2 matches are played, and (n - 1) / 2 + 1 teams advance to the next round.

Return  *the number of matches played in the tournament until a winner is decided.* 

 

Original
Python3
 **Example 1:** 

```
Input:n = 7Output: 6
Explanation: Details of the tournament: 
- 1st Round: Teams = 7, Matches = 3, and 4 teams advance.
- 2nd Round: Teams = 4, Matches = 2, and 2 teams advance.
- 3rd Round: Teams = 2, Matches = 1, and 1 team is declared the winner.
Total number of matches = 3 + 2 + 1 = 6.

```

 **Example 2:** 

```
Input:n = 14Output: 13
Explanation: Details of the tournament:
- 1st Round: Teams = 14, Matches = 7, and 7 teams advance.
- 2nd Round: Teams = 7, Matches = 3, and 4 teams advance.
- 3rd Round: Teams = 4, Matches = 2, and 2 teams advance.
- 4th Round: Teams = 2, Matches = 1, and 1 team is declared the winner.
Total number of matches = 7 + 3 + 2 + 1 = 13.

```

 

 **Constraints:** 

- 1 <= n <= 200

## Solution

**Language:** Python  
**Runtime:** 48 ms (beats 39.63%)  
**Memory:** 18.8 MB (beats 97.33%)  
**Submitted:** 2026-12-14T13:21:16.136Z  

```py
class Solution:
    def numberOfMatches(self, n: int) -> int:
        return n-1
        """
        c=0
        while n>1:
            rev=n//2
            c+=rev
            n=n-rev
        return c
        """
```

---

[View on LeetCode](https://leetcode.com/problems/count-of-matches-in-tournament/)