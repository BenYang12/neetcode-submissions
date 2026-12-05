# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        # l1, l2 -> return sum as a list 

        # Input: l1 = [1,2,3], l2 = [4,5,6]
        # Output: [5, 7, 9]

        dummy = ListNode(-1)
        cur = dummy
        carry = 0


        # loop while l1 exists, l2 exists, or carry is non-zero
        while l1 or l2 or carry:
            v1 = l1.val if l1 else 0
            v2 = l2.val if l2 else 0


            # new digit
            val = v1 + v2 + carry
            carry = val // 10
            val = val % 10

            cur.next = ListNode(val)



            # update pointers
            cur = cur.next
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None

        
        return dummy.next





        
            







            








