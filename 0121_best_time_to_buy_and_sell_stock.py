class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        max_profit = 0
        min_price = float('inf')
        for price in prices:
            if max_profit < price - min_price :
                max_profit = price - min_price

            if price < min_price:
                min_price = price

        return max_profit


# class Solution:
#     def maxProfit(self, prices: list[int]) -> int:
#         max_profit = 0
#         min_price = float('inf')
#         for price in prices:
#             max_profit = max(max_profit, price - min_price)
#             min_price = min(min_price, price)
#
#         return max_profit
