class Solution:
    def subarrayBitwiseORs(self, arr: list[int]) -> int:
        prev = {}
        ans = set()

        for x in arr:
            cur = {x: 1}

            for b, count in prev.items():
                new = x | b
                cur[new] = cur.get(new, 0) + count

            for i,j in cur.items():
                ans.add(i)
            prev = cur

        return len(ans)