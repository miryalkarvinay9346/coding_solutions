# Minimum Number of Operations to Move All Balls to Each Box

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

You have `n` boxes. You are given a binary string `boxes` of length `n`, where `boxes[i]` is `'0'` if the `ith` box is  **empty**, and `'1'` if it contains  **one**  ball.

In one operation, you can move  **one**  ball from a box to an adjacent box. Box `i` is adjacent to box `j` if `abs(i - j) == 1`. Note that after doing so, there may be more than one ball in some boxes.

Return an array `answer` of size `n`, where `answer[i]` is the  **minimum**  number of operations needed to move all the balls to the `ith` box.

Each `answer[i]` is calculated considering the  **initial**  state of the boxes.

 

Original
Python3
 **Example 1:** 

```
Input: boxes = "110"
Output: [1,1,3]
Explanation: The answer for each box is as follows:
1) First box: you will have to move one ball from the second box to the first box in one operation.
2) Second box: you will have to move one ball from the first box to the second box in one operation.
3) Third box: you will have to move one ball from the first box to the third box in two operations, and move one ball from the second box to the third box in one operation.

```

 **Example 2:** 

```
Input: boxes = "001011"
Output: [11,8,5,4,3,4]
```

 

 **Constraints:** 

- n == boxes.length
- 1 <= n <= 2000
- boxes[i] is either '0' or '1'.

## Solution

**Language:** Python  
**Runtime:** 2975 ms (beats 15.88%)  
**Memory:** 19.1 MB (beats 96.90%)  
**Submitted:** 2026-11-30T13:21:44.121Z  

```py
class Solution:
    def minOperations(self, boxes: str) -> list[int]:
        n=len(boxes)
        a=[0]*n
        for i in range(n):
            for j in range(n):
                if boxes[j]=='1':
                    a[i]+=abs(i-j)
        return a
```

---

[View on LeetCode](https://leetcode.com/problems/minimum-number-of-operations-to-move-all-balls-to-each-box/)