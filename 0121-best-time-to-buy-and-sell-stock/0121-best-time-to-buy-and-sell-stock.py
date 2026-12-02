class Solution(object):
    def maxProfit(self, prices):
        min_price=prices[0]
        max_profit=0
        n=len(prices)
        for i in range(n):
            if min_price>prices[i]:
                min_price=prices[i]
            else:
                profit = prices[i]-min_price

                if max_profit<profit:
                    max_profit=profit
        return max_profit