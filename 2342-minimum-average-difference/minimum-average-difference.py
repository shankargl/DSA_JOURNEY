class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        N=len(nums)
        prefix=[0]*(N+1)
        for i in range(N):
            prefix[i+1]=prefix[i]+nums[i]

        ans=float('inf')
        index=0
        for i in range(N):
            first=prefix[i+1]//(i+1)
            if i!=N-1:
                second=(prefix[-1]-prefix[-(N-i)])//(N-i-1)
                
                #print(prefix,first,second)
                result=abs(ceil(first-second))
                #print(result)
                if result<ans:
                    index=i
                    ans=result

            else:
                first=prefix[-1]//N
                if first<ans:
                    index=i
        return index