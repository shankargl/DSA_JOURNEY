class Solution:
    def secondHighest(self, s: str) -> int:
        seen=[]
        for i in s:
            if i.isdigit():
                if int(i) not in seen:
                    seen.append(int(i))
        
        seen.sort()

        return seen[-2] if len(seen)>1 else -1