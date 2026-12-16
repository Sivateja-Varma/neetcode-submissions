class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # i = 0
        # j = len(prices) - 1
        # max_profit_made = 0
        # while i < j:
        #     if prices[i] < prices[j]:
        #         max_profit = prices[j] - prices[i]
        #         max_profit_made = max(max_profit, max_profit_made)
        #         if prices[i]>prices[i+1]:
        #             i+=1
        #         else:
        #             j-=1 
        #     # elif prices[i]==prices[j]:
        #     #     i+=1
        #     #     j-=1           

        #     elif prices[i] > prices[j] and prices[i+1]<prices[i]:
        #         i += 1
        #     else:
        #         j -= 1          
        # return max_profit_made        
        i,j=0,1
        maxP=0
        while j < len(prices):
            if prices[i]<prices[j]:
                profit=prices[j]-prices[i]
                maxP=max(profit,maxP)
            else:
                i=j
            j+=1
        return maxP            


