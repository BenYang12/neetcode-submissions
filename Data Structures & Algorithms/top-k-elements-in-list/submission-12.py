class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        # nums -> return k most frequent elements

        # 1. hashmap {num: freq(num)}
        # 2. sort by ascending
        # 3. pop k elements into res array

        # TC: O(nlogn)
        # SC: O(n)

        # optimize with maxHeap, bring TC down to O(logn)



        numCount = {} # num: freq(num)
        for num in nums:
            numCount[num] = 1 + numCount.get(num, 0)

        
        # {1: 3, 2:2, 3: 1}
        maxHeap = []



        for num, freq in numCount.items():
            heapq.heappush(maxHeap, [-freq, num])
            

        res = []
        while len(res) < k:
            res.append(heapq.heappop(maxHeap)[1])

        return res



        