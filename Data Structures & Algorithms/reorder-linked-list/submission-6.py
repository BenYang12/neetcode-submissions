# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # Reorder Linked List -> [0, n-1, 1, n-2, 2, n-3, ...]
        # 0 -> 1 -> 2 -> 3 -> 4 -> 5 -> 6

        # split in half, reverse the second half
        # 0 -> 1 -> 2 -> 3 
        # 6 -> 5 -> 4

    
        # merge
        # 0 -> 6 -> 1 -> 5 -> 2 -> 4 -> 3

        # 1. find middle using slow and fast pointers
        slow, fast = head, head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next



        # 2. Reverse second half of list
        second = slow.next
        # break link
        slow.next = None

        prev = None
        while second:
            # save link
            tmp = second.next

            # reverse pointer
            second.next = prev


            # shift pointers
            prev = second
            second = tmp


        # 3. Merge
        first = head
        second = prev

        while second:
            # save links
            tmp1, tmp2 = first.next, second.next

            # redirect pointers
            first.next = second
            second.next = tmp1


            # shift
            first = tmp1
            second = tmp2


    
        


        

      

     



        


                
            