class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        mp={}
        for i in range(len(s)):
            mp[s[i]]=mp.get(s[i],0)+1

        if len(mp)<=k:
            return 0

        arr=sorted(mp.items(),key=lambda x:x[1])

        q=deque(arr)
        ans=0
        while len(q)>k:
            ele,freq=q.popleft()
            ans+=freq

        return ans


