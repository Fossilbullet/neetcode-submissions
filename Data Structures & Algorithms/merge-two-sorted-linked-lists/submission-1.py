# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        curr1 = list1;
        curr2 = list2;

        if((list1 != None and list2 == None) or ((list1 != None and list2 != None) and list1.val < list2.val)):
            head = curr1
            curr1 = curr1.next
        else:
            head = list2
            if(list2 != None):
                curr2 = curr2.next
        
        curacc = head

        while(curr1 != None and curr2 != None):
            if(curr1.val < curr2.val):
                curacc.next = curr1
                curr1 = curr1.next
                curacc = curacc.next
            else:
                curacc.next = curr2
                curr2 = curr2.next
                curacc = curacc.next
        

        while(curr1 != None):
            curacc.next = curr1
            curr1 = curr1.next
            curacc = curacc.next

        while(curr2 != None):
            curacc.next = curr2
            curr2 = curr2.next
            curacc = curacc.next
        
        return head