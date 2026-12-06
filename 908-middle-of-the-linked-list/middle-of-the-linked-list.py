# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        # arr=[]
        # temp=head
        # while temp:
        #     arr.append(temp.val)
        #     temp=temp.next
        
        # mid=len(arr)//2
        # del arr[mid:]

        # temp=head
        # for i in arr:
        #     temp.val=i
        #     temp=temp.next
        # return temp
        slow=head
        fast=head
        arr=[]
        while fast and fast.next:
            slow=slow.next
            fast=fast.next.next
        temp=slow
        return temp