# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        temp=head
        arr=[]
        while temp:
            arr.append(temp.val)
            temp=temp.next
        for i in range(len(arr)):
            if arr[i]!=arr[len(arr)-1-i]:
                return 1!=1
        return 1==1
        