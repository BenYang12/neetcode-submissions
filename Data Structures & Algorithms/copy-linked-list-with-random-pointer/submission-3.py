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
        # create deep copy of list

        # 1st pass -> make copies of all nodes
        # hashmap = {old: New}
        oldToNew = {None: None} # Old node -> Copy node
        curr = head
        while curr:
            oldToNew[curr] = Node(curr.val)
            curr = curr.next


        # 2nd pass -> interate through old nodes
        # access copies using hashmap -> make necessary pointer manipulations
        curr = head
        while curr:
            copy = oldToNew[curr]
            copy.next = oldToNew[curr.next]
            copy.random = oldToNew[curr.random]
            curr = curr.next
        
        return oldToNew[head]
        

       
        





     


        