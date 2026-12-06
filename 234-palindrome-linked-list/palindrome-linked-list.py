# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        # temp=head
        # arr=[]
        # while temp:
        #     arr.append(temp.val)
        #     temp=temp.next
        # for i in range(len(arr)):
        #     if arr[i]!=arr[len(arr)-1-i]:
        #         return 1!=1
        # return 1==1
        slow=head
        fast=head

        while fast and fast.next:
            fast=fast.next.next
            slow=slow.next
        
        prev=None
        while slow:
            temp=slow.next
            slow.next=prev
            prev=slow
            slow=temp
        
        first,second=head,prev

        while second:
            if first.val!=second.val:
                return False
            
            first=first.next
            second=second.next
        return True
        