# 78. Subsets - Given an integer array nums of unique elements, return all possible subsets (the power set).
              # The solution set must not contain duplicate subsets. Return the solution in any order.
              # Time - n * 2^n      Space - 2^n * n
class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:        
        arr = [1, 2, 3, 4]          # [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3], [4], [1, 4], [2, 4], [1, 2, 4], [3, 4], [1, 3, 4], [2, 3, 4], [1, 2, 3, 4]]
        subsets = 1 << len(arr)     # like - for 3 elements, no. of subsets will be 2^3 = 8
        print(subsets)              # 16
        new = []

        for num in range(subsets):
            curr_subset = []            # temp subset
            for i in range(len(arr)):
                if num & ( 1 << i ):    #  checking if the ith bit is set or not
                    curr_subset.append(arr[i])
            new.append(curr_subset)
        print(new)

