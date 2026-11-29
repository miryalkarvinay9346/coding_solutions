class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        nums=list(set(nums))
        for i in nums:
            k=i
            a=0
            while i>0:
                a=a*10+i%10
                i=i//10
            if a not in nums:
                return k
        return -1
                