class Solution:
    def countAlternatingSubarrays(self, nums: List[int]) -> int:
        N=len(nums)
        count=1
        ans=0
        for i in range(1,N):
            if nums[i]!=nums[i-1]:
                count+=1
            else:
                ans+=count*(count+1)//2
                count=1

        ans+=count*(count+1)//2
        return ans