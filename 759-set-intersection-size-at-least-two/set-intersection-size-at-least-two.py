class Solution:
    def intersectionSizeTwo(self, intervals: list[list[int]]) -> int:
        N=len(intervals)
        intervals.sort(key=lambda x : (x[1],-x[0]))

        ans=0
        p1,p2=-1,-1

        for left,right in intervals:
            if p2<left:
                ans+=2
                p1=right-1
                p2=right

            elif p1<left:
                ans+=1
                p1,p2=p2,right

        return ans