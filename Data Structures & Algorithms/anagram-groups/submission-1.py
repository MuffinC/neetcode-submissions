class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ref={}
        ans=[]
        for c in strs:
            z=list(c)
            z.sort()
            z="".join(z)
            if z not in ref:
                ref[z]=[c]
            else:
                ref[z].append(c)
        
        for v in ref.values():
            ans.append(v)

        return ans
        