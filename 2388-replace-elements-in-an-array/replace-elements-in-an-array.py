class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        mp={}
        for i in range(len(nums)):
            mp[nums[i]]=i

        ans=nums.copy()
        for j,k in operations:
            if j in mp:
                ind=mp[j]
                ans[ind]=k
                del mp[j]
                if ans[ind] not in mp:
                    mp[ans[ind]]=ind
        
        #print(mp)
        return ans