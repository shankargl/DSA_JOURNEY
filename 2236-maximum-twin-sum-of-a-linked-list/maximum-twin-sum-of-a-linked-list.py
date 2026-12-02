# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        stack=[]
        slow=head
        fast=head
        while fast is not None and fast.next is not None:
            slow=slow.next
            fast=fast.next.next
        
        while slow:
            stack.append(slow.val)
            slow=slow.next

        #print(stack)
        ans=float('-inf')
        l=len(stack)-1
        temp=head
        while l>=0:
            ans=max(ans,temp.val+stack[l])
            l-=1
            temp=temp.next

        return ans