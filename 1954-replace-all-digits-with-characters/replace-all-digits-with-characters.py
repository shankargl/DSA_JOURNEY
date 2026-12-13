class Solution:
    def replaceDigits(self, s: str) -> str:
        stack=[]
        for i in range(len(s)):
            if i%2==0:
                stack.append(s[i])
            else:
                val=int(s[i])
                char=chr((ord(stack[-1])-ord('a'))+val+ord('a'))
                stack.append(char)

        #print(stack)
        return "".join(stack)
