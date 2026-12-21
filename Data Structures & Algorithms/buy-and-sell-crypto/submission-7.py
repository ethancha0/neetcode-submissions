class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #maxProfit = lowest buy(past) - highest sell (today) 

        maxProfit = 0 
        lowestBuy = float('inf')

        for p in prices: 
            lowestBuy = min(lowestBuy, p)
            maxProfit = max(maxProfit, p - lowestBuy)

        return maxProfit