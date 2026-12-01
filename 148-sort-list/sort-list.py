# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
from Collections import List
class Solution:
    def sortList(self, head: ListNode | None) -> ListNode | None:
        arr=[]
        temp=head
        while temp:
            arr.append(temp.val)
            temp=temp.next
        arr.sort()

        temp=head
        for i in arr:
            temp.val=i
            temp=temp.next
        return head

        
