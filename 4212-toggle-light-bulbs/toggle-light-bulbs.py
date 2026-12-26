class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        mp=Counter(bulbs) # O(n) space

        ans=[]
        for i,j in mp.items():  # O(m)+O(mlogm)
            if j%2==1:
                ans.append(i)

        return sorted(ans)