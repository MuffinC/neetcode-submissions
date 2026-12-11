class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import Counter
        stack=Counter(nums)
        hold=[]
        for z,v in stack.items():
            hold.append((v,z))
        hold.sort(reverse=True)
        ans=[]
        for x in range(k):
            ans.append(hold[x][1])

        return ans