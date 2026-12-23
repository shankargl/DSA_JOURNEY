class Solution:
    def appealSum(self, s: str) -> int:
        N=len(s)
        mp={}
        ans=0
        for i in range(N):
            pre=mp.get(s[i],-1)

            ans+=(i-pre)*(N-i)

            mp[s[i]]=i

        return ans