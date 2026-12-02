class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # array points, integer k -> return k closest points to origin
        # for each point, calculate distance to origin
        # return k SMALLEST distances


        # negative points? Points outside of the first quadrant?


        # 1. Sort -> O(nlogn)
        # 2. min-heap -> O(n) + O(k * logn) 

        minHeap = [] # [distance, x, y]
        for x, y in points:
            distance = (x ** 2) + (y ** 2)
            minHeap.append([distance, x, y])
        
        heapq.heapify(minHeap)
        

        res = []
        while len(res) < k:
            temp = heapq.heappop(minHeap)
            res.append([temp[1], temp[2]])
    
        return res

            
        


        