class Solution:
    def minMoves2(self, nums: list[int]) -> int:
        nums.sort()
        mid=(0+len(nums)-1)//2
        ans=0
        for i in range(len(nums)):
            ans+=abs(nums[i]-nums[mid])


        return ans