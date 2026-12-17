class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        # hashing
        count = Counter(nums)

        return max(count, key = count.get)
        