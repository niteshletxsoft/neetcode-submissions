class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        bestBuy = prices[0]
        maxProfit = 0
        for sell in prices:
            maxProfit = max(maxProfit, sell - bestBuy)
            bestBuy = min(bestBuy, sell)
        return maxProfit