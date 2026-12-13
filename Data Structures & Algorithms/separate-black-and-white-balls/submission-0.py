class Solution:
    def minimumSteps(self, s: str) -> int:
        # n balls -> min number of swaps to segregate

        # quicksort -> 1. partition (two pointer)
        # every time we see a 0, shift it to left as much as we can
        # TC: O(n)
        # SC: O(1)


        l = 0
        res = 0

        for r in range(len(s)):
            if s[r] == "0":
                res += (r - l)
                l += 1
        return res

    


    
