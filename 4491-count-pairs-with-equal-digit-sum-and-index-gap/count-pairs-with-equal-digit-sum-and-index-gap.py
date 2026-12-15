from collections import defaultdict
from bisect import bisect_left

class Solution:
    def countPairs(self, nums: list[int], d: int) -> int:
        mp = defaultdict(list)

        for i in range(len(nums)):
            temp = nums[i]
            ans = 0

            while temp > 0:
                ans += temp % 10
                temp //= 10

            mp[ans].append(i)

        ans = 0

        for num in mp.values():
            n = len(num)

            for i in range(n):
                target = num[i] + d

                idx = bisect_left(num, target, i + 1)

                ans += n - idx

        return ans