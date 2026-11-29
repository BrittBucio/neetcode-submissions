class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        string1, string2 = {}, {}

        for c in s:
            string1[c] = 1 + (string1.get(c, 0))
        
        for c2 in t:
            string2[c2] = 1 + (string2.get(c2, 0))

        if string2 == string1:
            return True
        

        return False