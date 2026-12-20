class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        c=Counter(word)
        a=0
        for i in range(len(chars)):
            ch=chars[i]
            a+=min(c[ch],limits[i])
        return a
            