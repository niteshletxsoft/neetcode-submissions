class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        bestBuy = prices[0]
        maxProfit = 0
        for _,n in enumerate(prices):
            bestBuy = min(bestBuy, n)
            maxProfit = max(maxProfit, n - bestBuy)
        return maxProfit