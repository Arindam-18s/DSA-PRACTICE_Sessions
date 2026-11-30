# 4126. Count Valid K-Distance Strings - given two integers n and k. A string s of length n consisting of 
      # lowercase English letters is valid if s[i] and s[i + k] are different for every index 0 <= i < n - k.
      # Return the number of valid strings of length n, modulo 10^9 + 7.

class Solution:
    MOD = 10 ** 9 + 7
    def countValidStrings(self, n: int, k: int) -> int:
        N = n
        op = 1
        for i in range(N):
            curr = 26 if i < k else 25
            op = (op * curr) % self.MOD

        return op

# 4125. Find the Mirror Exception - An integer in nums is a Mirror Exception if reversing its digits (ignoring leading zeros) 
      # produces an integer that is not in nums. Return the value of the Mirror Exception, or -1 if none exists.
      # It is guaranteed that at most one distinct value in nums is a Mirror Exception, even if it appears multiple times.

class Solution:
    def findMirrorException(self, nums: list[int]) -> int:          # [19,18,18,18,91]
        unq_nums = set(nums)                                        # [91,81,81,81,19]
        for n in unq_nums:                                          # Ans - 18
            ghorano_number = int(str(n)[::-1])
            if ghorano_number not in unq_nums:
                return n
        return -1