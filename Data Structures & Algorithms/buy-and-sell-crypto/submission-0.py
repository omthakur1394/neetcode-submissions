class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        best_day = prices[0]
        total = 0
        for i in range(len(prices)):
            if prices[i] > best_day:
                total = max(total,prices[i] - best_day)
            best_day = min(best_day,prices[i])
        return total