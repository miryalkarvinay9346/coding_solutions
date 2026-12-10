class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        if min(nums)<k:
            return -1
        return len(set(nums))-(1 if k in nums else 0)
