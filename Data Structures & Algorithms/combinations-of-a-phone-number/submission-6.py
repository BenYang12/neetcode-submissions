class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        res = []
        digitToChar = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "qprs",
            "8": "tuv",
            "9": "wxyz",
        }

        # return all possible letter combinations that digits could represent
        # return answer in any order
        # Input: digits = "34"
        # Output: ["dg","dh","di","eg","eh","ei","fg","fh","fi"]


        # at index i, pick one character from the mapping of digits[i]
        # move to next digit
        # when length of build string == number of digits, formed one valid combination


        # classic decision tree problem:
        # 1. each level -> one digit
        # 2. each branch -> one possible character for that digit
        # backtracking allows us to explore all branches efficiently

        def backtrack(i, curStr):
            if len(curStr) == len(digits):
                res.append(curStr)
                return
            

            for c in digitToChar[digits[i]]:
               backtrack(i + 1, curStr + c) 
        

        if digits:
            backtrack(0, "")
        
        return res










    
        

        

        




      
    
        
      


