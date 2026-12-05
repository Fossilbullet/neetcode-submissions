class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        i = 0;
        j = 1;
        maxprofit = 0;
        while(i < len(prices) and j < len(prices)):
            if(prices[i] <= prices[j] and (maxprofit < (prices[j]-prices[i]))):
                maxprofit = prices[j]-prices[i];
                j = j + 1;
            elif(prices[i] <= prices[j] and (maxprofit >= (prices[j]-prices[i]))):
                j = j + 1;
            elif(prices[i] > prices[j]):
                i = j;
                j = j + 1;

        return maxprofit;
            
        