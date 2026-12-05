# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        if head==None:
            return None
        temp=head
        arr=[]
        while temp:
            arr.append(temp.val)
            temp=temp.next
        k=k%len(arr)

        arr.reverse()
        arr[:k]=reversed(arr[:k])
        arr[k:]=reversed(arr[k:])
        temp=head
        for i in arr:
            temp.val=i
            temp=temp.next
        return head

        