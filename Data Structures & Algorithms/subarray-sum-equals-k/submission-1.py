class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # if prefixSum[j] - prefixSum[i] = k, then subarray from index i + 1 to j has sum k
        # for each position, count how many earlier positions have a prefix sum equal to currentPrefixSum - k

        # nums = [2, -1, 1, 2], k = 2
        # {0: 1, 2: 2, 1: 1,4:1} 
        # res = 4

        res = 0
        curSum = 0
        prefixSums = {0:1} # prefixSums -> freq(prefixSums)

        for num in nums:
            curSum += num
            diff = curSum - k
            res += prefixSums.get(diff, 0)
            prefixSums[curSum] = 1 + prefixSums.get(curSum, 0)
        
        return res



        
        