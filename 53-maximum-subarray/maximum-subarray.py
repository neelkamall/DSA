class Solution(object):
    def maxSubArray(self, nums):
        total = 0
        best = nums[0]
        for num in nums:
            total += num
            if total > best:
                best = total
            if total < 0:
                total = 0
        return best                     
                         
       
        