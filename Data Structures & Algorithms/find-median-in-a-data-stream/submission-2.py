class MedianFinder:
    # initializes a MedianFinder object
    # add integers to a certain data structure
    # find median efficiently


    # edge cases -> negative numbers?

    # 1. sorting -> [1, 3, 2] -> [1, 2, 3]
    # O(nlogn) every time we call findMedian 


    # 2. Two Heaps 
    # To efficiently find the median while number keep coming
    # max-heap(small) stores smaller half of numbers
    # min-heap(large) stores larger half of the number 



    def __init__(self):
        self.small = []
        self.large = []
        

    def addNum(self, num: int) -> None:
        if self.large and num > self.large[0]:
            heapq.heappush(self.large, num)
        else:
            heapq.heappush(self.small, -num)

        # rebalance
        if len(self.small) > 1 + len(self.large):
            val = -1 * heapq.heappop(self.small)
            heapq.heappush(self.large, val)
        
        if len(self.large) > 1 + len(self.small):
            val = heapq.heappop(self.large)
            heapq.heappush(self.small, -val)
        

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return -1 * self.small[0]
        elif len(self.large) > len(self.small):
            return self.large[0]
        return (-1 * self.small[0] + self.large[0]) / 2.0
        
        