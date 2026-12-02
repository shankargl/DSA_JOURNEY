class Solution:
    def maxTurbulenceSize(self, arr: list[int]) -> int:
        N=len(arr)
        if N==1:
            return 1
        l=0
        ans=1
        sigh=''
        i=1
        while i<N:
            if arr[i-1]>arr[i] and sigh!='>':
                ans=max(ans,i-l+1)
                i+=1
                sigh='>'
            elif arr[i-1]<arr[i] and sigh!='<':
                ans=max(ans,i-l+1)
                i+=1
                sigh='<'
            else:
                i=i+1 if arr[i-1]==arr[i] else i
                l=i-1
                sigh=''


        return ans
