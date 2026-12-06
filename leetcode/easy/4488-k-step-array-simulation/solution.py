class Solution:
    def simulateArray(self, nums: list[int], k: int) -> list[int]:
        u=[]
        u=nums
        for i in range(k):
            u=nums[:]
            for j in range(len(nums)):
                if j>0 and nums[j]>nums[j-1]:
                    u[j]+=1
                if j<len(nums)-1 and nums[j]<=nums[j+1]:
                    u[j]-=1
            nums=u
        return nums
            