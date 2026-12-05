"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':

        # head of linked list -> create a deep copy

        # Two passes 
        # Pass 1: create a copy of every node, store mapping original_node -> copied node

        # Pass 2: use this map to connect next and random pointers for each copied node

        oldToNew = {None: None} # old node -> copied node


        # first pass -> create copies
        curr = head
        while curr:
            copy = Node(curr.val)
            oldToNew[curr] = copy
            curr = curr.next
        

        # second pass -> manipulate pointers for copy
        curr = head
        while curr:
            copy = oldToNew[curr]
            copy.next = oldToNew[curr.next]
            copy.random = oldToNew[curr.random]
            curr = curr.next
        

        return oldToNew[head]
        







     


        