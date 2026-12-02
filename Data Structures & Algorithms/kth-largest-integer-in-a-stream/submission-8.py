class KthLargest:
    # given a list of nums and k -> class that can add a new number, and
    # simultaneously return kth largest effiently


    def __init__(self, k: int, nums: List[int]):
        # k <= 0?
        # empty list nums?

        # 1. sort nums every time
        # [1, 2, 3, 3, 3]
        # TC: O(nlogn) * every time we add 

        # 2. Heap -> min-heap of size k
        # [6, 7, 8]
        # O(n * logk) -> add function TC
        self.k = k
        self.minHeap = nums

        heapq.heapify(self.minHeap) # O(n), self.minHeap is now a min-heap

        while len(self.minHeap) > self.k:
            heapq.heappop(self.minHeap)

    # [3, 5, 6]


    
    def add(self, val: int) -> int:
        heapq.heappush(self.minHeap, val) # O(logk)

        while len(self.minHeap) > self.k:
            heapq.heappop(self.minHeap)
        
        return self.minHeap[0]
        

        



        
