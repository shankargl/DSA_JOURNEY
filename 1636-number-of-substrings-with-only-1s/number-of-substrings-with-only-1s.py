class Solution:
    def numSub(self, s: str) -> int:
        ans=0
        mod=10**9+7
        ones=0
        for i in range(len(s)):
            if s[i]=='1':
                ones+=1
            else:
                ans+=(ones*(ones+1)//2)%mod
                ones=0

        ans+=(ones*(ones+1)//2)%mod
        return ans%mod