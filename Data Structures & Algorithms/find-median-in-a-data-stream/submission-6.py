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
        self.small = [] # max heap
        self.large = [] # min heap
        

    def addNum(self, num: int) -> None:
        # O(logn)
        if self.large and num > self.large[0]:
            heapq.heappush(self.large, num)
        else:
            heapq.heappush(self.small, -num)

        # rebalance
        # small heap too big
        if len(self.small) > len(self.large) + 1:
            heapq.heappush(self.large, -1 * heapq.heappop(self.small))
        
        elif len(self.large) > len(self.small) + 1:
            heapq.heappush(self.small,-heapq.heappop(self.large))
        


        
        

    def findMedian(self) -> float:
        # O(1)
        if len(self.small) > len(self.large):
            return float(-1 * self.small[0])
        elif len(self.large) > len(self.small):
            return float(self.large[0])
        else:
            return (self.large[0] + (-1 * self.small[0])) / 2.0

        
        
        