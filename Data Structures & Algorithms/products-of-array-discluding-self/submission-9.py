class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        # integer array nums -> return array answer, s.t. answer[i] = product of all elements of nums except nums[i]

        # prefix and suffix
        # for each element, need product of all elements before it and after it
        # pref[i] = product of all elements up to and including i coming from left
        # suff[i] = product of all elmenets up to and including i coming from right
        # res[i] = pref[i - 1] * suff[i + 1]

        # Input: nums = [1,2,3,4]
        # Output: [24, 12, 8, 6]

        # pref = [1,2,6,24]
        # suff = [24,24,12,4]
        # res = [24, 12, 8, 6]

        # O(n) time
        # O(n) space

        pref = []
        total = 1
        for num in nums:
            total *= num
            pref.append(total)

        
        suff = []
        total = 1
        for num in nums[::-1]:
            total *= num
            suff.append(total)
        suff.reverse()

        ans = [0] * len(nums)
        for i in range(len(nums)):
            left = pref[i - 1] if i >= 1 else 1
            right = suff[i + 1] if i < len(nums) - 1 else 1
            ans[i] = left * right
        
        return ans













        