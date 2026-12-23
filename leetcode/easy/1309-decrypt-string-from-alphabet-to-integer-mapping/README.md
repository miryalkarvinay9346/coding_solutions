# Decrypt String from Alphabet to Integer Mapping

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

You are given a string `s` formed by digits and `'#'`. We want to map `s` to English lowercase characters as follows:

- Characters (`'a'` to `'i'`) are represented by (`'1'` to `'9'`) respectively.
- Characters (`'j'` to `'z'`) are represented by (`'10#'` to `'26#'`) respectively.

Return *the string formed after mapping*.

The test cases are generated so that a unique mapping will always exist.

 

Original
Python3
 **Example 1:** 

```
Input: s = "10#11#12"
Output: "jkab"
Explanation: "j" -> "10#", "k" -> "11#", "a" -> "1", "b" -> "2".

```

 **Example 2:** 

```
Input: s = "1326#"
Output: "acz"

```

 

 **Constraints:** 

- `1 <= s.length <= 1000`
- `s` consists of digits and the `'#'` letter.
- `s` will be a valid string such that mapping is always possible.

## Solution

**Language:** Python  
**Runtime:** 1 ms (beats 29.54%)  
**Memory:** 19.4 MB (beats 5.15%)  
**Submitted:** 2026-12-23T12:51:19.313Z  

```py
class Solution:
    def freqAlphabets(self, s: str) -> str:
        res = ""
        i=0
        while i<len(s):
            if i+2<len(s) and s[i+2]=='#':
                num=int(s[i:i+2])
                res+=chr(ord('a') + num-1)
                i+=3
            else:
                num=int(s[i])
                res+=chr(ord('a') + num-1)
                i+=1
        return res
```

---

[View on LeetCode](https://leetcode.com/problems/decrypt-string-from-alphabet-to-integer-mapping/)