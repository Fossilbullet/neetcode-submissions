class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        r = l + 1
        maxProf = 0

        while(r < len(prices)):
            maxProf = max(maxProf, prices[r]-prices[l])

            if(prices[r] < prices[l]):
                l = r
            
            r += 1
        
        return maxProf