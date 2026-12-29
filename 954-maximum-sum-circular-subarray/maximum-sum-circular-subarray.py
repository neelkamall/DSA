class Solution(object):
    def maxSubarraySumCircular(self, nums):
        total = nums[0]
        best = cur_max = nums[0]
        best_min = cur_min = nums[0]
        for i in nums[1:]:
            cur_max = max(i, cur_max + i)
            best = max(best, cur_max)

            cur_min = min(i, cur_min + i)
            best_min = min(best_min, cur_min)
            
            total += i
        if best < 0:
            return best
        return max(best, total - best_min)        
        