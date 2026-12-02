class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # array stones -> run simulation until at most one stones remains, 
        # return weight of last stone or 0 if none remain

        # all stones positive weights?

        # How can we access the two largest stones at start of simulation?
        # 1. sort -> O(n * nlogn)
        # 2. max-heap -> O(nlogn)

        maxHeap = [-s for s in stones]
        heapq.heapify(maxHeap) # O(n)

       
        while len(maxHeap) >= 2:
            first = heapq.heappop(maxHeap) # O(logn)
            second = heapq.heappop(maxHeap) # O(logn)

            difference = abs((-1 * first) - (-1 * second))

            if difference > 0:
                heapq.heappush(maxHeap, -1 * difference)
        
        return (-1 * maxHeap[0]) if maxHeap else 0
            
            













        




        