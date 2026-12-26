class Solution:
    def findTheWinner(self, n: int, k: int) -> int:
        stack=[num for num in range(1,n+1)]

        pre=0
        while len(stack)>1:
            now=(pre+k-1)%len(stack)
            stack.pop(now)
            pre=now

        return stack[0]