class Solution:
    def trap(self, nums: List[int]) -> int:
        leftmax = 0
        rightmax = 0
        ans = 0
        i = 0
        j = len(nums) -1
        while i < j:
            leftmax = max(leftmax,nums[i])
            rightmax = max(rightmax,nums[j])
            if leftmax < rightmax:
                ans += leftmax - nums[i]
                i +=1
            else:
                ans += rightmax - nums[j]
                j -=1
        return ans 

        