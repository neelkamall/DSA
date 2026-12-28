class Solution(object):
    def maxProfit(self, prices):
        left = 0
        best = 0
        for right in range(1, len(prices)):
            if prices[left] > prices[right]:
                left = right
            else:
                best = max(best, prices[right] - prices[left])    
        return best        
        
        