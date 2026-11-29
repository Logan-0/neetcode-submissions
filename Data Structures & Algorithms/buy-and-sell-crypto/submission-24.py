class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        r = 1
        profit = 0
        for r in range(len(prices)):
            if prices[l]>prices[r]:
                l = r
                r += 1
            else:
                profit = max(prices[r]-prices[l], profit)
            r +=1
        return profit