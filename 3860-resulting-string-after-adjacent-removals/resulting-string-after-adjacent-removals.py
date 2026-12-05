class Solution:
    def resultingString(self, s: str) -> str:
        stack=[]
        for i in range(len(s)):
            if not stack:
                stack.append(s[i])
                continue
            last=stack.pop()
            diff=(ord(s[i])-ord(last)+26)%26
            #print(diff)
            if (diff==1 or diff==25):
                continue
            else:
                stack.append(last)
                stack.append(s[i])

        return ''.join(stack)