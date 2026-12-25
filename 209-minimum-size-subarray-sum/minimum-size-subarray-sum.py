class Solution(object):
    def minSubArrayLen(self, target, nums):
        if sum(nums)<target:
            return 0

        left = 0
        total = 0
        best = len(nums)
        for right in range(len(nums)):
            total += nums[right]

            while total >= target:
                best = min(best, right - left + 1)
                total -= nums[left]
                left += 1
        return best        
        