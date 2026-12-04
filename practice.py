from typing import List
class Solution:         # KnapSack Approach - intuition Comes From Items, Cost, Budget
    def solve_using_KnpSck_Recursion(self, N, items, budget, dp, free_copies, min_price):
        if N == 0:
            return budget // min_price

        if dp[N][budget] != -1:
            return dp[N][budget]
        
        take = 0
        price = items[N - 1][1]     # Price of the Current item
        if price <= budget:
            take = (1 + free_copies[N - 1] 
                      + self.solve_using_KnpSck_Recursion(N - 1, items, budget - price, dp, free_copies, min_price))
        not_take = self.solve_using_KnpSck_Recursion(N - 1, items, budget, dp, free_copies, min_price)

        dp[N][budget] = max(take, not_take)
        return dp[N][budget]

    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        free_copies = []
        min_price = float('inf')
        N = len(items)
        dp = [[-1 for _ in range(budget + 1)]for _ in range(N + 1)]

        for i in range(N):      # Storing the amount of free copies we can get if we buy item i
            min_price = min(min_price, items[i][1])     # Finding the Minimum Price of An item on the items list
            copy = 0
            for j in range(N):      # O(N^2)
                if i != j and items[j][0] % items[i][0] == 0:
                    copy += 1
            free_copies.insert(i, copy)

        return self.solve_using_KnpSck_Recursion(N, items, budget, dp, free_copies, min_price)

sol = Solution()
print(sol.maximumSaleItems([[2, 4], [3, 2], [4, 1], [6, 4], [12, 4]], 8))
           
