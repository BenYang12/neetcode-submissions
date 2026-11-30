class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # nums -> length of longest consecutive sequence of elements that can be formed
        # Input: nums = [2,20,4,10,3,4,5]
        # Output: 3

        # only start counting when we find beginning of a consequtive sequence
        # num is start of sequence if num - 1 does not exist -> use a Hash Set
        # this guarantees each consecutive sequence is counted exactly once!
        # once start of sequence is identified, keep checking if num + 1, num + 2 exist

        numSet = set(nums)
        longest = 0

        for num in numSet:
            if num - 1 not in numSet:
                # num is start of a sequence
                length = 1
                while num + length in numSet:
                    length += 1
                longest = max(longest, length)
        
        return longest





       

        



        