class Solution:
    def isPalindrome(self, s: str) -> bool:
        res = "".join(char.lower() for char in s if char.isalnum())
        j = len(res) - 1 
        i = 0
        while i < j:
            if res[i] != res[j]:
                return False
            i +=1
            j -=1 
        return True
            

       