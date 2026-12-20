class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        sum_min = 0
        sum_max = 0


        st = []
        for i in range(n + 1):
            while st and (i == n or nums[st[-1]] >= nums[i]):
                mid = st.pop()
                left = mid - (st[-1] if st else -1)
                right = i - mid
                sum_min += nums[mid] * left * right
            st.append(i) if i < n else None


        st = []
        for i in range(n + 1):
            while st and (i == n or nums[st[-1]] <= nums[i]):
                mid = st.pop()
                left = mid - (st[-1] if st else -1)
                right = i - mid
                sum_max+= nums[mid] * left * right
            st.append(i) if i < n else None

        return sum_max - sum_min