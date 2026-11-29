class Solution:
    def countValidStrings(self, n: int, k: int) -> int:
        if n<=k:
            return (26**n)%((10**9)+7)
        else:
            return ((26**k)*(25**(n-k)))%((10**9)+7)