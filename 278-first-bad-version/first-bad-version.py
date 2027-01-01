# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        i=1
        l=n
        ans=0
        while i<=l:
            mid=(i+l)//2
            if isBadVersion(mid):
                ans=mid
                l=mid-1
            elif isBadVersion(mid)==False:
                i=mid+1
            else:
                l=mid-1

        return ans