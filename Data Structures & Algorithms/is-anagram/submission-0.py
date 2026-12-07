class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        res  = sorted(s)
        ans = sorted(t)
        return res == ans 
       
        
        