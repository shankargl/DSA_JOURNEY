class Solution:
    def zeroFilledSubarray(self, nums: list[int]) -> int:
        N=len(nums)
        ans=0
        l=0
        for i in range(N):
            if nums[i]==0:
                l+=1
            else:
                ans+=l*(l+1)//2
                l=0
        ans+=l*(l+1)//2
        return ans
        