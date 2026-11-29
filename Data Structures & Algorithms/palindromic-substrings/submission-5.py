class Solution:
    def countSubstrings(self, s: str) -> int:
        # string s -> return number of substrings within s that are palindromes
        # iterate through s, expand from middle 
        # different substrings are counted as different palindromes even if string contents are same

        count = 0


        # count odd substrings
        for i in range(len(s)):
            l, r = i, i
            while l >= 0 and r < len(s) and s[l] == s[r]:
                count += 1
                l -= 1
                r += 1
        
        # count even substrings
        for i in range(len(s)):
            l, r = i, i + 1
            while l >= 0 and r < len(s) and s[l] == s[r]:
                count += 1
                l -= 1
                r += 1
        

        return count
    
        


                
            

       



        