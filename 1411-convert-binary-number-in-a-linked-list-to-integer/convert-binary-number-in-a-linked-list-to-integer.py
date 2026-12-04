# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def getDecimalValue(self, head: ListNode | None) -> int:
        arr=[]
        while head:
            arr.append(str(head.val))
            head=head.next
        return int("".join(arr),2)
        