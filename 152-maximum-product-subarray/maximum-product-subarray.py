class Solution(object):
    def maxProduct(self, nums):
        big = nums[0]
        small = nums[0]
        best = nums[0]
        for i in nums[1:]:
            if i < 0:
                small, big = big, small
            big = max(i, big * i)
            small = min(i, small * i)
            best = max(best, big)  
        return best     
        