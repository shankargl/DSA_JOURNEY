class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        mp={}
        for ch in arr:
            mp[ch]=mp.get(ch,0)+1

        count=0
        for frq in mp:
            if mp[frq]==1:
                count+=1

            if count==k:
                return frq


        return ""