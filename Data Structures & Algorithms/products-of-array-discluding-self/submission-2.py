class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pref=[]
        suff=[]
        for x in range(len(nums)-1):
            if pref:
                pref.append(pref[-1]*nums[x])
            else:
                pref.append(nums[x])
        
        for y in range(len(nums)-1,0,-1):
            if suff:
                suff.append(suff[-1]*nums[y])
            else:
                suff.append(nums[y])    

        ans=[]
        for z in range(len(nums)):
            if z==0:
                ans.append(suff[len(suff)-1])
            elif z==len(nums)-1:
                ans.append(pref[len(pref)-1])
            else:
                ans.append(suff[len(suff)-1-z]*pref[z-1])
        

        return ans    
        