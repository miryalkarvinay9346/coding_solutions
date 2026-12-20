class Solution:
    def extremumRatioSum(self, nums: list[int]) -> int:
        a=0
        c=1
        for  i in range(1,len(nums)):
            if nums[i]==nums[i-1]:
                c+=1
            else:
                c=1
            a+=c
        return a+1
            
            