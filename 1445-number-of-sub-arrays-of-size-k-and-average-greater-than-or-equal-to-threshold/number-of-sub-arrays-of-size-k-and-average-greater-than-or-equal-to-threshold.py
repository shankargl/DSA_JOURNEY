class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        ans=0
        l=0
        total=0
        for i in range(len(arr)):
            total+=arr[i]
            while i-l+1>k:
                total-=arr[l]
                l+=1
            if (i-l+1)==k:
                avg=total/k
                if avg>=threshold:
                    ans+=1
            elif i-l+1>k:
                total-=arr[l]
                l+=1
        return ans