class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        N=len(nums)
        ans=0
        q=deque()
        used=False
        i=0
        while i<N:
            if nums[i]==1:
                q.append(nums[i])
            elif not used:
                used=True
                q.append(0)
            else:
                val=q.popleft()
                while q and val!=0:
                    val=q.popleft()
                q.append(0)
            ans=max(ans,len(q)-1)
            i+=1
        return ans