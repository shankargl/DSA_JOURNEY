class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        N = len(hamsters)
        count= 0
        i=0
        while i<N:
            if hamsters[i]=='H':
                if i+1<N and hamsters[i+1]==".":
                    count+=1
                    i+=3
                elif i>0 and hamsters[i-1]=='.':
                    count+=1
                    i+=1
                else:
                    return -1

            else:
                i+=1

        return count