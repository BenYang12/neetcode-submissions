class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        # initially, every node is its own component
        # when we add an edge (u, v)
        # if u and v are already in same component -> cycle
        # that edge is exactly the redundant connection
        # if they are in different components, safely merge them
        # first edge that fails to union is the answer
        par = [i for i in range(len(edges) + 1)]
        rank = [1] * (len(edges) + 1)

        def find(n):
            res = n
            while res != par[res]:
                res = par[res]
            return res
        

        def union(n1, n2):
            p1, p2 = find(n1), find(n2)

            if p1 == p2:
                # cycle
                return False
            

            if rank[p1] > rank[p2]:
                par[p2] = p1
                rank[p1] += rank[p2]
            else:
                par[p1] = par[p2]
                rank[p2] += rank[p1]
            
            return True
        
        for n1, n2 in edges:
            if not union(n1, n2):
                return [n1, n2]
        