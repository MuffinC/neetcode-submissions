class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums)<=1: return len(nums)
        ans=1
        nums=list(set(nums))
        nums.sort()
        l=0
        for r in range(1,len(nums)):
            if nums[r]==nums[l]+(r-l):
                ans=max(ans, r-l+1)
            else:
                l=r
        return ans