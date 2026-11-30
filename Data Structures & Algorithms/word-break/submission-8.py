class Solution:
    # TC: O(n * m * k)
    # SC: O(n)
    # where n is length of s, m is number of words in wordDict, k = max length of word in wordDict
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # string s, dictionary wordDict -> return boolean

        # Input: s = "neetcode", wordDict = ["neet","code"]
        # Output: true, "neetcode" can be segmented as "neet code"

        # Brute Force:
        # try every single prefix until we find matching word
        # O(n * n)

        # Brute Force 2:
        # check every word in dictionary, and see if it matches substring in s
        # O(n * m), more efficient since m < n

        # Bottom-up DP:
        # solve problem from end of the string toward the start
        # dp[i] means whether the string s[i:] can be segmented
        # dp[i] = true if s[i:] can be segmented
        dp = [False] * (len(s) + 1)
        dp[len(s)] = True # empty string is valid 

        for i in range(len(s) - 1, -1, -1):
            for w in wordDict:
                if (i + len(w)) <= len(s) and s[i: i + len(w)] == w:
                    dp[i] = dp[i + len(w)]
                if dp[i]:
                    break
        return dp[0]

        




        
       




        