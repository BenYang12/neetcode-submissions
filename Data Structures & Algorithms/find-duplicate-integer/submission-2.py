class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # find cycle with slow, fast pointers
        # to find that integer, set a pointer at head, and run both until they meet
        slow, fast = 0, 0

        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]

            if slow == fast:
                break
            

        slow2 = 0
        while True:
            slow = nums[slow]
            slow2 = nums[slow2]
            if slow == slow2:
                return slow



















  
        
            




        