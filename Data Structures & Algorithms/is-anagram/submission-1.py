class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count_1 = Counter(s)
        count_2 = Counter(t)
        return count_1 == count_2
      
       
        
        