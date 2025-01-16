from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_ = prices[0]
        profit = 0
        for i in range(1, len(prices)):
            """
            at i = 1, cost = 1 - 7 = -6
            at i = 2, cost = 5 - 1 = 4
            at i = 3, cost = 3 - 1 = 2
            """
            cost = prices[i] - min_ 


            """
            at i = 1, profit = max(0, -6) = 0
            at i = 2, profit = max(0, 4) = 4
            at i = 3, profit = max(2, 4) = 4
            """
            profit = max(profit, cost)


            """
            at i = 1, min_ = min(7, 1) = 1
            at i = 2, min_ = min(1, 5) = 1
            at i = 3, min_ = min(1, 3) = 1
            """
            min_ = min(min_, prices[i])

        return profit









s = Solution()
prices = [7,1,5,3,6,4]
# Output: 5
# Explanation: Buy on day 2 (price = 1) and sell on day 5 (price = 6), profit = 6-1 = 5.
# Note that buying on day 2 and selling on day 1 is not allowed because you must buy before you sell.
# Example 2:
print("Max profit", s.maxProfit(prices=prices))



prices = [7,6,4,3,1]
# Output: 0
# Explanation: In this case, no transactions are done and the max profit = 0.
print("Max profit", s.maxProfit(prices=prices))
