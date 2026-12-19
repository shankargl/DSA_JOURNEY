class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        N=len(s)
        ans=""
        for i in range(len(words)):
            ans+=words[i]

            if len(ans)>N:
                break
            
            if ans==s:
                return True

        return False