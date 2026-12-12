class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        first = nums[0]
        second = None

        for i in range(1, len(nums)):
            if abs(nums[i]) >= abs(first):
                second = first
                first = nums[i]

            elif second is None or abs(nums[i]) > abs(second):
                second = nums[i]

        prod=first*second
        if prod==0:
            return 0
        if prod<0:
            ans=prod*(-10**5)
            return ans

        return prod*(10**5)