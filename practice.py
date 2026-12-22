class Solution:
    def findXOR(self, l: int, r: int) -> int:
        # code here
        op = 0
        while l <= r:
            op ^= l 
            l += 1
        return op

sol = Solution()
print(sol.findXOR(5, 9))