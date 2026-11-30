class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        # nums -> return k most frequent elements

        # 1. hashmap {num: freq(num)}
        # 2. sort by ascending
        # 3. pop k elements into res array

        # TC: O(nlogn)
        # SC: O(n)


        numCount = {} # num: freq(num)
        for num in nums:
            numCount[num] = 1 + numCount.get(num, 0)

        
        # {1: 3, 2:2, 3: 1}
        temp = []
        for num, freq in numCount.items():
            temp.append([freq, num])
        temp.sort()

        res = []
        while len(res) < k:
            res.append(temp.pop()[1])
        

        return res



        