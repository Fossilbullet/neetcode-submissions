class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProf = 0
        l = 0
        r = l+1

        while r < len(prices):
            potentialProf = prices[r] - prices[l]
            maxProf = max(maxProf, potentialProf)

            if prices[r] < prices[l]:
                l = r
            r += 1
        
        return maxProf
        