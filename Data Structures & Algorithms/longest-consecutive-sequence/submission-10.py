class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        # TC: O(n)
        # SC: O(n)
        numSet = set(nums)
        res = 0

        for num in nums:
            if num - 1 not in numSet:
                # num is start of a sequence
                length = 1
                while num + length in numSet:
                    length += 1
                res = max(res, length)
        return res
        