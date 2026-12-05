class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxprofit = 0
        minbuy = prices[0]

        for i in range(0, len(prices)):
            minbuy = min(minbuy, prices[i])
            profit = prices[i] - minbuy
            maxprofit = max(maxprofit, profit)

        return maxprofit
