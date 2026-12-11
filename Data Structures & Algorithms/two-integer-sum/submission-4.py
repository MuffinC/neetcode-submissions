class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        stack={}
        for ind,v in enumerate(nums):
            z=target-v
            if z in stack: 
                return [stack[z],ind]
            stack[v]=ind
        return []
    