class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        current = 0
        res = 0
        right = len(heights) -1 
        while left < right:
            #find the are 
            l = right - left
            b = min(heights[left],heights[right])
            res = l * b 
            current = max(current,res)
            if heights[left] < heights[right]:
                left +=1 
            else:
                right -=1 
        return current 
            