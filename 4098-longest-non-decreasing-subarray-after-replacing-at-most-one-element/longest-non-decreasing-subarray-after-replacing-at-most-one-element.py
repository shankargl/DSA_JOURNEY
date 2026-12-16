class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        previous=0
        n=len(nums)
        res=0
        i=0
        while i<len(nums):
            j=i
            while j+1<n and nums[j]<=nums[j+1]:
                j+=1
            leng=j-i+1
            res=max(res,min(leng+1,n))

            if i>=2:
                left=nums[i-2]<=nums[i]
                right=i+1<n and nums[i-1]<=nums[i+1]
                
                if left or right:
                    res=max(res,leng+previous)
            previous=leng
            i=j+1

        return res