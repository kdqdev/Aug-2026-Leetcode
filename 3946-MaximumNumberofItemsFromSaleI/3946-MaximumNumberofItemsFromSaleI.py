# Last updated: 11/28/2026, 3:59:18 PM
1class Solution:
2    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
3        cheapest = min(price for factor, price in items)
4
5        dp = [money // cheapest for money in range(budget + 1)]
6
7        for factor, price in items:
8            gain = sum(other % factor == 0 for other, _ in items)
9
10            for money in range(budget, price - 1, -1):
11                dp[money] = max(dp[money], dp[money-price] + gain)
12            
13        return dp[budget]