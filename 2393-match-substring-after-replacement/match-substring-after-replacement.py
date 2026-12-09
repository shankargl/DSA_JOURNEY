from collections import defaultdict

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        mp = defaultdict(set)

        for i, j in mappings:
            mp[i].add(j)

        n, m = len(s), len(sub)

        for i in range(n - m + 1):
            l = 0

            while l < m:
                if s[i+l] == sub[l]:
                    l += 1
                    continue

                if s[i+l] not in mp[sub[l]]:
                    break

                l += 1

            if l == m:
                return True

        return False


