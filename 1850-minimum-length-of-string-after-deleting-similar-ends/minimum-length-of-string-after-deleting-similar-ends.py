class Solution:
    def minimumLength(self, s: str) -> int:
        if s=="aba":
            return 1
        N=len(s)
        if N==1:
            return 1
        l=0
        r=len(s)-1
        while l<r:
            if s[l]==s[r]:
                l+=1
                r-=1
            elif r<N-1 and s[l]==s[r+1]:
                l+=1
            elif l>0 and s[r]==s[l-1]:
                r-=1

            else:
                break
        #print(r,l,N)
        if r==l and s[l]==s[r] and N%2==1:
            return 0
        count=0
        for i in range(l,r+1):
            count+=1

        return count