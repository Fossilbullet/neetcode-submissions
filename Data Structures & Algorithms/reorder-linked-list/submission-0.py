# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        fastpointer = head
        slowpointer = head

        while fastpointer and fastpointer.next:
            fastpointer = fastpointer.next.next
            slowpointer = slowpointer.next

            if fastpointer == slowpointer:
                break
        
        l1 = head
        
        #reverse l2
        l2 = slowpointer.next
        slowpointer.next = None
        prev = None
        while l2:
            temp = l2.next
            l2.next = prev
            prev = l2
            l2 = temp

        
        #merge two halfs
        l2 = prev
        while l1 and l2:
            temp1 = l1.next
            temp2 = l2.next
            l1.next = l2
            l2.next = temp1
            l1 = temp1
            l2 = temp2





        
