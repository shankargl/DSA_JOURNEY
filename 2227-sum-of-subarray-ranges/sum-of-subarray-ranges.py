class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        N=len(nums)
        ans=0
        for i in range(N):
            mx=float('-inf')
            mn=float('inf')

            for j in range(i,N):
                mx=max(mx,nums[j])
                mn=min(mn,nums[j])

                ans+=mx-mn

        return ans
