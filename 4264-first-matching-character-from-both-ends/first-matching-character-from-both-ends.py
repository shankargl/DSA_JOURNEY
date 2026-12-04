class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        i=0
        l=len(s)-1
        while i<=l:
            if s[i]==s[l]:
                return i
            i+=1
            l-=1

        return -1